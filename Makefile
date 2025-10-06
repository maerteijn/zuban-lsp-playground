.PHONY: install lint format test coverage 

default: install

install:
	uv sync --extra dev

lint:
	uv run zmypy src
	uv run ruff check

format:
	uv run ruff check --fix
	uv run ruff format

test:
	uv run pytest tests src/zuban_lsp_playground

coverage:
	uv run pytest --cov=zuban_lsp_playground tests src/zuban_lsp_playground --cov-report=term



