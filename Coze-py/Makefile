.PHONY: install test run clean
install:
	pip install -r requirements/dev.txt

test:
	pytest -v --cov=src tests/

run:
	uvicorn src.api.endpoints:app --reload

clean:
    find . -name '*.pyc' -delete
	find . -name '_pycache_' -delete
	rm -rf .pytest_cache .coverage