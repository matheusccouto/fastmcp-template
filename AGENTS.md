# AGENTS.md

## Commands

- Install / sync: `uv sync` (use `uv sync --locked` in CI; commit `uv.lock` after dependency changes)
- Run server (uses `fastmcp.json`, defaults to stdio): `uv run fastmcp run`
- Run over HTTP: `uv run fastmcp run --transport http --host 127.0.0.1 --port 8000`
- Format check / fix: `uv run ruff format --check` / `uv run ruff format`
- Lint: `uv run ruff check`
- Type check: `uv run ty check`
- Test: `uv run pytest`

## Conventions

- Expose the `FastMCP` instance as `mcp` in `server.py` (referenced by `fastmcp.json`).
- Test MCP tools, resources, and prompts in-process with `fastmcp.Client(mcp)` and async `pytest` tests (`asyncio_mode = "auto"`, no `@pytest.mark.asyncio` decorator needed).
- Keep `ruff` (`select = ["ALL"]`) and `ty` (`all = "error"`) green without adding new broad ignores; `assert` (`S101`) is allowed only under `tests/`.
- Run format check, lint, type check, and tests before finishing any change.

## Primary Documentation

- FastMCP: https://gofastmcp.com/llms.txt (append `.md` to doc URLs for Markdown)
- uv: https://docs.astral.sh/uv/llms.txt
- ruff: https://docs.astral.sh/ruff/llms.txt
- ty: https://docs.astral.sh/ty/llms.txt
- pytest: https://docs.pytest.org/en/stable/
- GitHub Actions: https://docs.github.com/api/article/body?pathname=/en/actions/
