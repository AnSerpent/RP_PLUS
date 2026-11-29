.PHONY: help install run fmt fmt-check lint typecheck test check

help:
	@echo "install    Install dependencies with uv"
	@echo "run        Run the desktop app"
	@echo "fmt        Format with ruff"
	@echo "fmt-check  Check formatting without changing files"
	@echo "lint       Run ruff"
	@echo "typecheck  Run pyright"
	@echo "test       Run pytest"
	@echo "check      Format check + lint + typecheck + tests"

install:
	uv sync

run:
	uv run python main.py

fmt:
	uv run ruff format .

fmt-check:
	uv run ruff format --check .

lint:
	uv run ruff check .

typecheck:
	uv run pyright

test:
	uv run pytest

check: fmt-check lint typecheck test
