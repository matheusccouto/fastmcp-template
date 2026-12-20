# AGENTS.md

## Verification

Run before finishing any change (and commit `uv.lock` after dependency changes):

```bash
uv run ruff format --check && uv run ruff check && uv run ty check && uv run pytest
```

Run the server locally (reads `fastmcp.json`): `uv run fastmcp run`

## Rules

- Do not weaken `ruff` or `ty` rules in `pyproject.toml` or add `# noqa` / `# type: ignore` suppressions without a specific reason.
- Test MCP tools, resources, and prompts in-process via `fastmcp.Client(mcp)` — do not spawn a server or bypass MCP by calling tool functions directly.

## Docs

- FastMCP: https://gofastmcp.com/llms.txt (append `.md` to doc URLs for Markdown)
- uv: https://docs.astral.sh/uv/llms.txt
- ruff: https://docs.astral.sh/ruff/llms.txt
- ty: https://docs.astral.sh/ty/llms.txt
- pytest: https://docs.pytest.org/en/stable/
- GitHub Actions: https://docs.github.com/api/article/body?pathname=/en/actions/
