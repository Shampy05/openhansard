.PHONY: install fix check dev db db_reset test test-unit test-integration test-failed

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

db:
	docker compose up -d --wait db
db_reset:
	docker compose down -v
	$(MAKE) db

# make test                                  all tests
# make test T=tests/unit                     one suite (folder)
# make test T=tests/unit/test_parse.py       one file
# make test T=path/test_x.py::TestThing      one class
# make test T=path/test_x.py::test_thing     one test (::TestThing::test_thing in a class)
# make test K=timeout                        tests whose name matches
# make test ARGS="-x -vv"                    extra pytest flags
# Starts the database unless T is under tests/unit.
test: $(if $(filter tests/unit%,$(T)),,db)
	uv run pytest $(if $(T),"$(T)") $(if $(K),-k "$(K)") $(ARGS)

test-unit:
	uv run pytest tests/unit $(ARGS)

test-integration: db
	uv run pytest tests/integration $(ARGS)

# Only the tests that failed last time.
test-failed: db
	uv run pytest --last-failed --last-failed-no-failures none $(ARGS) || [ $$? -eq 5 ]
