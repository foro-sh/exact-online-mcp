import base64
import json

import httpx
import pytest
from fastmcp.exceptions import ToolError

from exact_mcp import uploads

from .test_bookkeeping import DOCUMENT_ID, Books, server  # noqa: F401
from .test_tools import call

PDF = b"%PDF-1.7 receipt"
METHODS = {"put": "PUT", "get": "GET", "delete": "DELETE"}


class FakeStorage:
    """foro's presign endpoint and the bucket behind it. A URL only works for the method it was
    signed for, and stops working once `expired` is set, as a real presigned URL does."""

    def __init__(self) -> None:
        self.objects: dict[str, bytes] = {}
        self.presigned: list[dict] = []
        self.expired = False
        self.deletes_fail = False

    def __call__(self, request: httpx.Request) -> httpx.Response:
        if request.url.host == "api.foro.test":
            assert request.url.path == "/v1/storage/presign"
            assert request.headers["authorization"] == "Bearer storage-token"
            body = json.loads(request.content)
            self.presigned.append(body)
            method = METHODS[body["op"]]
            return httpx.Response(
                200,
                json={
                    "url": f"https://s3.test/projects/exact/{body['key']}?X-Amz-Signature={method}",
                    "method": method,
                    "headers": {},
                    "expires_at": "2026-11-28T12:15:00Z",
                },
            )
        if self.expired or request.url.params["X-Amz-Signature"] != request.method:
            return httpx.Response(403)
        path = request.url.path
        if request.method == "PUT":
            self.objects[path] = request.read()
            return httpx.Response(200)
        if request.method == "GET":
            return httpx.Response(200, content=self.objects[path]) if path in self.objects else httpx.Response(403)
        if self.deletes_fail:
            return httpx.Response(500)
        self.objects.pop(path, None)
        return httpx.Response(204)


@pytest.fixture(autouse=True)
def storage(monkeypatch):
    fake = FakeStorage()
    monkeypatch.setattr(uploads, "http", httpx.AsyncClient(transport=httpx.MockTransport(fake)))
    monkeypatch.setenv("FORO_STORAGE_URL", "https://api.foro.test/v1/storage/")
    monkeypatch.setenv("FORO_STORAGE_TOKEN", "storage-token")
    return fake


async def put(created: dict, data: bytes) -> httpx.Response:
    """What the agent's curl does."""
    return await uploads.http.request(created["method"], created["upload_url"], content=data)


async def test_a_file_put_to_the_upload_url_is_stored_as_a_document(server, exact, storage):  # noqa: F811
    exact.handler = books = Books({})
    created = await call(server, "create_upload", {"file_name": "inv.pdf"})
    assert created["curl"] == f"curl --fail -T inv.pdf '{created['upload_url']}'"
    assert created["max_bytes"] == 10_000_000
    assert storage.presigned[0]["op"] == "put"
    assert storage.presigned[0]["key"].startswith("tmp/uploads/")
    assert storage.presigned[0]["expires_in"] == 15 * 60
    assert storage.presigned[0]["max_bytes"] == 10_000_000

    assert (await put(created, PDF)).status_code == 200
    result = await call(server, "upload_document", {"upload_id": created["upload_id"]})

    assert result["bytes"] == len(PDF)
    assert books.posted == [
        ("Documents", {"Subject": "document.pdf", "Type": 20}),
        (
            "DocumentAttachments",
            {"Document": DOCUMENT_ID, "FileName": "document.pdf", "Attachment": base64.b64encode(PDF).decode()},
        ),
    ]
    assert storage.objects == {}
    with pytest.raises(ToolError, match="Nothing was uploaded"):
        await call(server, "upload_document", {"upload_id": created["upload_id"]})


async def test_an_upload_is_only_for_the_user_who_made_it(server, caller):  # noqa: F811
    caller("alice")
    created = await call(server, "create_upload")
    await put(created, PDF)
    caller("bob")
    with pytest.raises(ToolError, match="Nothing was uploaded"):
        await call(server, "upload_document", {"upload_id": created["upload_id"]})


async def test_an_expired_url_takes_no_file(server, storage):  # noqa: F811
    created = await call(server, "create_upload")
    storage.expired = True
    assert (await put(created, PDF)).status_code == 403
    storage.expired = False
    with pytest.raises(ToolError, match="Nothing was uploaded"):
        await call(server, "upload_document", {"upload_id": created["upload_id"]})


@pytest.mark.parametrize(
    ("data", "refusal"), [(b"%PDF" + b"x" * 20, "larger than"), (b"MZ\x90 an exe", "none of these"), (b"", "none")]
)
async def test_what_exact_cant_take_is_refused_and_deleted(server, storage, monkeypatch, data, refusal):  # noqa: F811
    monkeypatch.setattr(uploads, "MAX_ATTACHMENT_BYTES", 20)
    created = await call(server, "create_upload")
    await put(created, data)
    with pytest.raises(ToolError, match=refusal):
        await call(server, "upload_document", {"upload_id": created["upload_id"]})
    assert storage.objects == {}


async def test_an_upload_id_cant_reach_outside_its_prefix(server, storage):  # noqa: F811
    with pytest.raises(ToolError, match="isn't an upload_id"):
        await call(server, "upload_document", {"upload_id": "upl_../../other/key"})
    assert storage.presigned == []


async def test_without_project_storage_create_upload_says_how_to_turn_it_on(server, monkeypatch):  # noqa: F811
    monkeypatch.delenv("FORO_STORAGE_URL")
    with pytest.raises(ToolError, match="storage = true"):
        await call(server, "create_upload")


async def test_a_failed_delete_still_returns_the_stored_document(server, exact, storage):  # noqa: F811
    exact.handler = Books({})
    created = await call(server, "create_upload")
    await put(created, PDF)
    storage.deletes_fail = True
    result = await call(server, "upload_document", {"upload_id": created["upload_id"]})
    assert result["document_id"] == DOCUMENT_ID
    assert "Don't call upload_document" in result["warning"]


@pytest.mark.parametrize("args", [{}, {"upload_id": "upl_x", "content_base64": "JVBERg==", "file_name": "a.pdf"}])
async def test_upload_document_takes_exactly_one_source(server, args):  # noqa: F811
    with pytest.raises(ToolError, match="either upload_id or content_base64"):
        await call(server, "upload_document", args)


def test_file_types_are_told_apart_by_their_first_bytes():
    assert uploads.file_type(b"\xef\xbb\xbf  <?xml version") == ("application/xml", ".xml")
    assert uploads.file_type(b"\x89PNG\r\n\x1a\n...") == ("image/png", ".png")
    assert uploads.file_type(b"\xff\xd8\xff\xe0") == ("image/jpeg", ".jpg")
    assert uploads.file_type(b"PK\x03\x04") is None
    assert uploads.file_type(b"<html><script>") is None
