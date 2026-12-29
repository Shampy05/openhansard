.PHONY: install fix check dev

PORT ?= 8000

install:
	uv sync

fix:
	uv run ruff check --fix .
	uv run ruff format .

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy

dev:
	uv run fastapi dev src/openhansard/main.py --port $(PORT)
