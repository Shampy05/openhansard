## Commands
- Before finishing a change, run `make fix`, then `make check` and `make test`.
- `make test` takes `T=<path or test id>`, `K=<name>` and `ARGS="<pytest flags>"`. `make test-failed` reruns failures.
- While iterating, `uv run pytest` is fine if the database is up (`make db`).

## Tests
- `tests/unit/` needs no network or database. `tests/integration/` needs Postgres.
- Integration tests currently use the development database, so don't write to it.
