# Magi 2.5 MCP Server

[![Powered by MuAPI](https://img.shields.io/badge/Powered%20by-MuAPI-6366f1?style=flat-square)](https://muapi.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![MCP compatible](https://img.shields.io/badge/MCP-compatible-green?style=flat-square)](https://modelcontextprotocol.io)

> **Status:** Magi 2.5 is available on [MuAPI](https://muapi.ai/magi-2.5). Join the waitlist on that page to get access and we will email your access details. The default endpoint IDs below are the live Magi 2 routes (1080p video with generated audio, 4–30 s clips); the endpoint list, fields and pricing for Magi 2.5 are sent with your access details.

A focused [Model Context Protocol](https://modelcontextprotocol.io) server for the **Magi 2.5 API** through [MuAPI](https://muapi.ai/magi-2.5), for Claude, Cursor, Windsurf and any MCP client. Get a key at [muapi.ai/access-keys](https://muapi.ai/access-keys).

## Included tools

| Tool | MuAPI endpoint | Purpose |
| --- | --- | --- |
| `magi_2_5_text_to_video` | `magi-2-text-to-video` | Video from a text prompt |
| `magi_2_5_image_to_video` | `magi-2-image-to-video` | Animate one image |
| `magi_2_5_reference_to_video` | `magi-2-reference-to-video` | Guide with image, video and audio references |
| `muapi_predict_result` | | Poll a prediction by `request_id` |
| `muapi_account_balance` | | Read MuAPI credit balance |

Endpoint IDs are set with `MAGI25_T2V_ENDPOINT`, `MAGI25_I2V_ENDPOINT` and `MAGI25_REF_ENDPOINT`. Defaults are the live `magi-2-*` routes; set them to the Magi 2.5 IDs from your access email.

## Quick start

```bash
git clone https://github.com/Anil-matcha/magi-2.5-mcp.git
cd magi-2.5-mcp
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export MUAPI_API_KEY=your_muapi_key_here
# optional: override with the Magi 2.5 endpoint IDs from your access email
# export MAGI25_T2V_ENDPOINT=...
python mcp_stdio.py
```

## Claude Code

```bash
claude mcp add magi-2.5 -- python /absolute/path/to/magi-2.5-mcp/mcp_stdio.py
```

## Cursor, Windsurf, Claude Desktop

```json
{
  "mcpServers": {
    "magi-2.5": {
      "command": "python",
      "args": ["/absolute/path/to/magi-2.5-mcp/mcp_stdio.py"],
      "env": { "MUAPI_API_KEY": "${MUAPI_API_KEY}" }
    }
  }
}
```

## HTTP bridge and Docker

```bash
python mcp_server.py   # http://localhost:8000/docs
docker build -t magi-2.5-mcp . && docker run --rm -p 8000:8000 -e MUAPI_API_KEY="$MUAPI_API_KEY" magi-2.5-mcp
```

## Development

```bash
python -m unittest discover -s tests -v
```

## Related projects

- [Magi 2.5 on MuAPI](https://muapi.ai/magi-2.5) — landing page and waitlist
- [MuAPI video generation guide](https://muapi.ai/docs/video-generation) — shared async workflow
- [MuAPI API keys](https://muapi.ai/access-keys) — create a key
- [Magi-2.5-API](https://github.com/Anil-matcha/Magi-2.5-API) — Python guide
- [magi-2.5-mcp](https://github.com/Anil-matcha/magi-2.5-mcp) — MCP server
- [magi-2.5-comfyui](https://github.com/Anil-matcha/magi-2.5-comfyui) — ComfyUI nodes
- [n8n-nodes-magi25](https://github.com/Anil-matcha/n8n-nodes-magi25) — n8n node
- [Magi 2 on MuAPI](https://muapi.ai/magi-2) — live Magi 2 API page
- [awesome-ai-video-models](https://github.com/Anil-matcha/awesome-ai-video-models) — video model hub

<sub>Keywords: Magi 2.5 MCP, Magi 2.5 MCP server, Magi 2.5 API, Magi 2.5 Claude, Magi 2.5 Cursor.</sub>

> ⚠️ Output must comply with MuAPI's and the underlying provider's terms and applicable law.

## License

MIT. See [LICENSE](LICENSE).
