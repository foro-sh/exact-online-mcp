"""Uploads through foro's project storage, so a file reaches upload_document without being typed
out as Base64.

create_upload asks foro for a presigned PUT URL under tmp/uploads/<caller>/<upload_id>, and the
agent PUTs the file straight to object storage. Storage checks the signature, so foro's gate is
never in the way. upload_document(upload_id) reads the file back inside a normal MCP request,
where the caller's Exact token can be had, and deletes it once it's in Exact. foro expires
anything under tmp/ after a day, which covers uploads nobody stored."""

import hashlib
import os
import re
import secrets

import httpx

from .toolsets.documents import MAX_ATTACHMENT_BYTES

TTL = 15 * 60

# What Exact takes as an attachment here, told apart by the file's first bytes.
FILE_TYPES = (
    (b"%PDF-", "application/pdf", ".pdf"),
    (b"\x89PNG\r\n\x1a\n", "image/png", ".png"),
    (b"\xff\xd8\xff", "image/jpeg", ".jpg"),
    (b"<?xml", "application/xml", ".xml"),
)

UPLOAD_ID = re.compile(r"upl_[0-9a-f]{32}")

# Read per call, so a test can swap it.
http = httpx.AsyncClient(timeout=30)


class UploadError(ValueError):
    pass


def file_type(data: bytes) -> tuple[str, str] | None:
    head = data.removeprefix(b"\xef\xbb\xbf").lstrip()
    for magic, content_type, extension in FILE_TYPES:
        if head.startswith(magic):
            return content_type, extension
    return None


def key(caller: str | None, upload_id: str) -> str:
    """Each caller only ever reads under its own prefix, so another user's upload_id finds nothing."""
    owner = hashlib.sha256((caller or "").encode()).hexdigest()[:32]
    return f"tmp/uploads/{owner}/{upload_id}"


async def presign(op: str, object_key: str, **extra) -> dict:
    """foro's answer: {url, method, headers, expires_at}."""
    url, token = os.environ.get("FORO_STORAGE_URL"), os.environ.get("FORO_STORAGE_TOKEN")
    if not url or not token:
        raise UploadError(
            "Uploads need foro project storage, which this deploy doesn't have: set `storage = true` under "
            "[tool.foro] in pyproject.toml and redeploy. Until then, upload_document takes a tiny file as "
            "content_base64."
        )
    response = await http.post(
        f"{url.rstrip('/')}/presign",
        json={"op": op, "key": object_key, **extra},
        headers={"Authorization": f"Bearer {token}"},
    )
    if response.is_error:
        raise UploadError(f"foro storage refused to presign a {op}: {response.status_code} {response.text[:200]}")
    return response.json()


async def create(caller: str | None) -> dict:
    upload_id = "upl_" + secrets.token_hex(16)
    signed = await presign("put", key(caller, upload_id), expires_in=TTL, max_bytes=MAX_ATTACHMENT_BYTES)
    return {"upload_id": upload_id, **signed}


async def take(upload_id: str, caller: str | None) -> tuple[bytes, str]:
    """The uploaded file and its extension, checked. delete() it once it's in Exact."""
    if not UPLOAD_ID.fullmatch(upload_id):
        raise UploadError(f"{upload_id!r} isn't an upload_id from create_upload.")
    signed = await presign("get", key(caller, upload_id))
    data = bytearray()
    async with http.stream(signed.get("method", "GET"), signed["url"], headers=signed.get("headers")) as response:
        # S3 answers 403 rather than 404 for a missing object when the signer can't list the bucket.
        if response.status_code in (403, 404):
            raise UploadError(
                f"Nothing was uploaded to {upload_id}: PUT the file to its upload_url first. If it was already "
                "stored in Exact, made by another user, or its URL expired before the PUT, call create_upload "
                "for a new one."
            )
        if response.is_error:
            raise UploadError(f"Reading upload {upload_id} back from storage failed: {response.status_code}.")
        async for chunk in response.aiter_bytes():
            data += chunk
            if len(data) > MAX_ATTACHMENT_BYTES:
                break
    kind = file_type(bytes(data))
    if len(data) > MAX_ATTACHMENT_BYTES:
        problem = f"The uploaded file is larger than {MAX_ATTACHMENT_BYTES:,} bytes."
    elif kind is None:
        problem = "Only PDF, PNG, JPEG and XML files can be stored, and the uploaded file is none of these."
    else:
        return bytes(data), kind[1]
    await delete(upload_id, caller)
    raise UploadError(problem + " Call create_upload for a new upload.")


async def delete(upload_id: str, caller: str | None) -> None:
    signed = await presign("delete", key(caller, upload_id))
    response = await http.request(signed.get("method", "DELETE"), signed["url"], headers=signed.get("headers"))
    if response.is_error and response.status_code != 404:
        raise UploadError(f"Deleting upload {upload_id} from storage failed: {response.status_code}.")
