PYTHON ?= uv run python
ALEMBIC ?= uv run alembic

.PHONY: run migrate setup

run:
	@$(PYTHON) -m source

migrate:
	@$(ALEMBIC) revision -m '$(shell date +"%b %d %H:%M" | tr '[:upper:]' '[:lower:]')'
	@$(ALEMBIC) upgrade head

setup:
	@touch bot.db
	@$(ALEMBIC) upgrade head
