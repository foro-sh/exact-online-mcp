## [0.6.2](https://github.com/foro-sh/exact-online-mcp/compare/v0.6.1...v0.6.2) (2026-12-03)

### Bug Fixes

* declare writes closed-world so they don't read as exfiltration ([cf0df89](https://github.com/foro-sh/exact-online-mcp/commit/cf0df897459d021bf27702e8982ce5a8e57d81d5))
* **deps:** upgrade fastmcp, joserfc and opentelemetry-api for advisories ([828c15c](https://github.com/foro-sh/exact-online-mcp/commit/828c15cf2679937bbbf2fe564b8b1a4f63819ebf))
* merge closed-world writes and dependency advisories ([#27](https://github.com/foro-sh/exact-online-mcp/issues/27)) ([13b69a3](https://github.com/foro-sh/exact-online-mcp/commit/13b69a345ac44e044f60352d39711bb46f4e65ad))
* pin open-world annotations on every tool and the tested fastmcp floor ([eaba93d](https://github.com/foro-sh/exact-online-mcp/commit/eaba93d8c28c36fe95945dba2ab7df3584222ca3))

## [0.6.1](https://github.com/foro-sh/exact-online-mcp/compare/v0.6.0...v0.6.1) (2026-11-25)

### Bug Fixes

* point the handshake icon at an https URL ([cb5c5ce](https://github.com/foro-sh/exact-online-mcp/commit/cb5c5ce8655def9aab390507a4c70cdff036e031))

## [0.6.0](https://github.com/foro-sh/exact-online-mcp/compare/v0.5.0...v0.6.0) (2026-11-25)

### Features

* describe the server for the MCP Registry ([ca28d81](https://github.com/foro-sh/exact-online-mcp/commit/ca28d81743026682ef8ef3a72ae227e2f24c77d9))
* list the server in the MCP Registry ([#16](https://github.com/foro-sh/exact-online-mcp/issues/16)) ([afec381](https://github.com/foro-sh/exact-online-mcp/commit/afec38109178af4d900959cb8d8df63b432c4c45))

## [0.5.0](https://github.com/foro-sh/exact-online-mcp/compare/v0.4.1...v0.5.0) (2026-11-23)

### Features

* advertise the Exact Online logo in the MCP handshake ([35ac2ea](https://github.com/foro-sh/exact-online-mcp/commit/35ac2ea91cee7b47756fdfa454d4b1bb6fdc7fbe))

## [0.4.1](https://github.com/foro-sh/exact-online-mcp/compare/v0.4.0...v0.4.1) (2026-11-23)

### Bug Fixes

* **deps:** bump dnspython to 2.9.2 for CVE-2026-128089 ([4bc6404](https://github.com/foro-sh/exact-online-mcp/commit/4bc640442fd4af34a2fbdf1cff86221296183771))

## [0.4.0](https://github.com/foro-sh/exact-online-mcp/compare/v0.3.0...v0.4.0) (2026-11-23)

### Features

* show the Exact Online logo as the connector icon ([b9f8061](https://github.com/foro-sh/exact-online-mcp/commit/b9f80612825a97b50fa17918fe7c3a7dd691e7a7))
* show the Exact Online logo as the connector icon ([#17](https://github.com/foro-sh/exact-online-mcp/issues/17)) ([989a1e1](https://github.com/foro-sh/exact-online-mcp/commit/989a1e1531531d915efac05e8eabc57f53644f49))

## [0.3.0](https://github.com/foro-sh/exact-online-mcp/compare/v0.2.1...v0.3.0) (2026-11-11)

### Features

* act as each caller's own Exact user with a per-user grant ([2477654](https://github.com/foro-sh/exact-online-mcp/commit/247765459a9aa4c65d080395c86cdc3862c1ba86)), closes [foro-sh/platform#1722](https://github.com/foro-sh/platform/issues/1722)

## [0.2.1](https://github.com/foro-sh/exact-online-mcp/compare/v0.2.0...v0.2.1) (2026-11-11)

### Bug Fixes

* declare the python runtime so foro can deploy with package.json present ([16f1985](https://github.com/foro-sh/exact-online-mcp/commit/16f1985c5ebb1bb6eeb92c29c068c08f50e6d262))

## [0.2.0](https://github.com/foro-sh/exact-online-mcp/compare/v0.1.0...v0.2.0) (2026-11-10)

### Features

* list every tool and let foro policy decide ([b55eeb6](https://github.com/foro-sh/exact-online-mcp/commit/b55eeb677eee367f332f1387418eea2221df39d5))

## [0.1.0](https://github.com/foro-sh/exact-online-mcp/compare/v0.0.0...v0.1.0) (2026-11-10)

### ⚠ BREAKING CHANGES

* a deploy configured with TOKEN_STORE_URL and
TOKEN_STORE_KEY must run connect again and add the `exact` grant.

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>

### Features

* add a bookkeeping toolset that books and matches entries ([f9b79b3](https://github.com/foro-sh/exact-online-mcp/commit/f9b79b387748ca1bf74fc546698ce96ba488461c))
* add a scoped query toolset for the resources no tool covers ([e39f0b0](https://github.com/foro-sh/exact-online-mcp/commit/e39f0b0f06f571426d402f942f89f93fb34a7b8c))
* add balance sheet, cash position, budget and payment behaviour tools ([d29a748](https://github.com/foro-sh/exact-online-mcp/commit/d29a74891c557154bcae21b1fcd97c6a843cbcad))
* add exact online client with rotation-safe token store ([df0fc32](https://github.com/foro-sh/exact-online-mcp/commit/df0fc32769dcd5f4faecd213fe1b7fcd3953a3a3))
* add ledger, purchase and report tools ([249a487](https://github.com/foro-sh/exact-online-mcp/commit/249a487f919cdf0e8188481393c1d9c071b0c9ed))
* add one-time connect cli to seed the token store ([fa6ff81](https://github.com/foro-sh/exact-online-mcp/commit/fa6ff81a87deae9a17fd916b72dc49c6647cded6))
* add toolsets for orders, projects, crm, subscriptions, documents and changes ([87f571e](https://github.com/foro-sh/exact-online-mcp/commit/87f571e7a95f4815f1c3c069299fc2a8412a95f6))
* **client:** post records and xml uploads to exact ([c4c93a4](https://github.com/foro-sh/exact-online-mcp/commit/c4c93a44721e25073329a08ea215685e813dd6dc))
* connect through foro's redirect instead of a local command ([31e6094](https://github.com/foro-sh/exact-online-mcp/commit/31e609480c74a2d03a6e3aecce3d5dd5685c366b)), closes [foro-sh/platform#1645](https://github.com/foro-sh/platform/issues/1645)
* declare the exact grant so foro prefills Connect ([f9cd7b0](https://github.com/foro-sh/exact-online-mcp/commit/f9cd7b033ba731bf1292d43255f60cd84a3635e9)), closes [foro-sh/platform#1654](https://github.com/foro-sh/platform/issues/1654)
* expose read-only accounting tools over streamable http ([e83d845](https://github.com/foro-sh/exact-online-mcp/commit/e83d8452b878b52350b6808284d8dbfffa92cb91))
* get exact tokens from foro's upstream broker ([738ba9c](https://github.com/foro-sh/exact-online-mcp/commit/738ba9c7863bdfbe3071981b0d853ee9139fcafb))
* pass query parameters to read functions and skip $top on bulk endpoints ([99ecec7](https://github.com/foro-sh/exact-online-mcp/commit/99ecec72e09b509285857caec41b492144340cb9))

### Bug Fixes

* **bookkeeping:** close gaps found researching exact's api ([71fc628](https://github.com/foro-sh/exact-online-mcp/commit/71fc628783fcd556bcb373d6717bf86a01ca54b7))
* **bookkeeping:** close gaps found testing against a live company ([286cbf0](https://github.com/foro-sh/exact-online-mcp/commit/286cbf0f72194e07395536f5143bc65bde425e5d))
* **bookkeeping:** list every unmatched payment, and steer the booking prompt ([80efb44](https://github.com/foro-sh/exact-online-mcp/commit/80efb44b9ba0482901e231aec1c0e0d6a8421c4f))
* **bookkeeping:** send vat codes padded as exact holds them ([329d9d2](https://github.com/foro-sh/exact-online-mcp/commit/329d9d2ced061be109dce52acd81d6974601f130))
* bump certifi to 2026.10.23 (GHSA-6q48-6c7w-9gw2) ([f8e97cb](https://github.com/foro-sh/exact-online-mcp/commit/f8e97cb41444d84ed15d9c69c9cac6047bc9070a))
* catch in the server what live testing showed only exact refusing ([6ee38c2](https://github.com/foro-sh/exact-online-mcp/commit/6ee38c2a0c8f211b11dd8bf45886ce5eca41bdef))
* **documents:** download attachments from their url, as the listing's field is empty ([9b64233](https://github.com/foro-sh/exact-online-mcp/commit/9b64233bc23451c040dc3d6b9be773798e98c395))
* round VAT as an invoice does, and close gaps found in review ([67fd41e](https://github.com/foro-sh/exact-online-mcp/commit/67fd41e825cc945ee265d4ab7cd7d8779830b813))
* tell per-minute from daily rate limits without a reset header ([d92b0ad](https://github.com/foro-sh/exact-online-mcp/commit/d92b0adb3a47016b590a22793432a5c584d3102c))
* **tokens:** keep a broker token with no expiry until Exact refuses it ([fca3c3c](https://github.com/foro-sh/exact-online-mcp/commit/fca3c3cbec28da65adab501cfab013be92e937b0)), closes [foro-sh/platform#1676](https://github.com/foro-sh/platform/issues/1676)
