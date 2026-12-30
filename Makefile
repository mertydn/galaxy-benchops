# OLIT_ROOT names the checkout of the agent under test.
OLIT_ROOT ?= $(HOME)/orbit/browser
export OLIT_ROOT

.PHONY: format lint test check

format:
	black .
	ruff check . --fix

lint:
	black --check .
	ruff check .

test:
	pytest tests -q

check: lint test
