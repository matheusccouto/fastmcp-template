# fastmcp-template

Minimal Python 3.15 template for [FastMCP](https://gofastmcp.com/) servers powered by `uv`, `ruff`, `ty`, `pytest`, and GitHub Actions.

## Quickstart

```bash
uv sync
uv run fastmcp run
```

Runs over Streamable HTTP at `http://127.0.0.1:8000/mcp` (configured in `fastmcp.json`). Override to stdio locally with `uv run fastmcp run --transport stdio`.

## Checks

```bash
uv run ruff format --check
uv run ruff check
uv run ty check
uv run pytest
```

## Using This Template

After creating a repository from this template, replace `fastmcp-template` / `fastmcp_template` in:

1. `src/fastmcp_template/` directory name
2. `pyproject.toml` (`project.name`, `project.description`, `project.scripts`)
3. `fastmcp.json` (`source.path`)
4. `src/<your_pkg>/__init__.py`, `src/<your_pkg>/server.py`, and `tests/test_server.py`
5. `README.md`, `LICENSE`, and `uv.lock` (run `uv sync`)
