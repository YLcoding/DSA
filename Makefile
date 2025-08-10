.PHONY: help install install-dev test test-cov lint format clean docs run cf-help cf-create cf-test cf-list cf-examples

# Default target
help:
	@echo "Available commands:"
	@echo "  install      - Install production dependencies"
	@echo "  install-dev  - Install development dependencies"
	@echo "  test         - Run tests"
	@echo "  test-cov     - Run tests with coverage"
	@echo "  lint         - Run linting checks"
	@echo "  format       - Format code with black and isort"
	@echo "  clean        - Clean up build artifacts"
	@echo "  docs         - Build documentation"
	@echo "  run          - Run the main module"
	@echo ""
	@echo "Codeforces-style testing:"
	@echo "  cf-help      - Show Codeforces testing help"
	@echo "  cf-examples  - Create example problems"
	@echo "  cf-list      - List all problems"
	@echo "  cf-create    - Create a new problem"
	@echo "  cf-test      - Test a solution"

# Installation
install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"
	pre-commit install

# Testing
test:
	pytest

test-cov:
	pytest --cov=src --cov-report=html --cov-report=term-missing

# Code quality
lint:
	flake8 src/ tests/
	mypy src/
	bandit -r src/

format:
	black .
	isort .

# Cleanup
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	rm -rf .coverage
	find . -type d -name __pycache__ -delete
	find . -type f -name "*.pyc" -delete

# Documentation
docs:
	cd docs && make html

# Run the main module
run:
	python -m src.dsa_project.core

# Codeforces-style testing commands
cf-help:
	@echo "Codeforces-style Testing Commands:"
	@echo "  make cf-examples          - Create example problems"
	@echo "  make cf-list              - List all problems"
	@echo "  make cf-create PROBLEM=name - Create a new problem"
	@echo "  make cf-test PROBLEM=name SOLUTION=solution - Test a solution"
	@echo ""
	@echo "Direct CLI usage:"
	@echo "  python -m src.dsa_project.cli --help"
	@echo "  python -m src.dsa_project.cli create <problem_name>"
	@echo "  python -m src.dsa_project.cli add-test <problem> <test_name> <input> <output>"
	@echo "  python -m src.dsa_project.cli create-solution <problem> <solution_name>"
	@echo "  python -m src.dsa_project.cli test <problem> <solution>"
	@echo "  python -m src.dsa_project.cli run <problem> <solution> -i input.txt"

cf-examples:
	python examples/create_example_problems.py

cf-list:
	python -m src.dsa_project.cli list-problems -v

cf-create:
	@if [ -z "$(PROBLEM)" ]; then \
		echo "Error: PROBLEM name is required. Usage: make cf-create PROBLEM=problem_name"; \
		exit 1; \
	fi
	python -m src.dsa_project.cli create $(PROBLEM)

cf-test:
	@if [ -z "$(PROBLEM)" ] || [ -z "$(SOLUTION)" ]; then \
		echo "Error: PROBLEM and SOLUTION names are required."; \
		echo "Usage: make cf-test PROBLEM=problem_name SOLUTION=solution_name"; \
		exit 1; \
	fi
	python -m src.dsa_project.cli test $(PROBLEM) $(SOLUTION) 