# DSA Project

A modern Python development environment for Data Structures and Algorithms projects.

## Features

- 🐍 Python 3.11+ support
- 📦 Modern package management with `pyproject.toml`
- 🧪 Comprehensive testing setup with pytest
- 🎨 Code formatting with Black and isort
- 🔍 Type checking with mypy
- 📚 Documentation with Sphinx
- 🔒 Security scanning with bandit
- ✅ Pre-commit hooks for code quality
- 🏆 **Codeforces-style testing framework** for DSA problems

## Prerequisites

- Python 3.11 or higher
- pip (latest version)
- git

## Quick Start

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd DSA
```

### 2. Create a virtual environment
```bash
# Using venv (recommended)
python -m venv .venv

# Activate the virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install dependencies
```bash
# Install all dependencies including development tools
pip install -e ".[dev]"

# Or install from requirements.txt
pip install -r requirements.txt
```

### 4. Set up pre-commit hooks
```bash
pre-commit install
```

### 5. Create example problems (optional)
```bash
# Create example problems for Codeforces-style testing
make cf-examples
```

## Project Structure

```
DSA/
├── src/                    # Source code
│   └── dsa_project/       # Main package
│       ├── core.py        # Data structures & algorithms
│       ├── testing.py     # Codeforces-style testing framework
│       └── cli.py         # Command-line interface
├── tests/                 # Unit tests
├── problems/              # Codeforces-style problems
│   └── 01_problem_name/   # Indexed problem folders
│       ├── input/         # Input test cases
│       ├── output/        # Expected outputs
│       ├── solutions/     # Solution implementations
│       └── README.md      # Problem description
├── examples/              # Example scripts
├── docs/                  # Documentation
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore rules
├── pyproject.toml        # Project configuration
├── requirements.txt      # Dependencies
├── dsa                   # CLI wrapper script
└── README.md            # This file
```

## Development Workflow

### Code Formatting
```bash
# Format code with Black
black .

# Sort imports with isort
isort .

# Check code style with flake8
flake8 .
```

### Testing
```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_example.py
```

### Type Checking
```bash
# Run mypy type checker
mypy src/
```

### Security Scanning
```bash
# Run bandit security scanner
bandit -r src/
```

### Codeforces-Style Testing
```bash
# Use the convenient dsa script (recommended)
./dsa --help

# Problems are automatically indexed (01_problem_name) and use first solution automatically
# Just use the problem index: ./dsa test 1

# Create example problems
make cf-examples

# List all problems
./dsa list-problems

# Create a new problem (automatically indexed)
./dsa create my_problem

# Test a solution (uses first solution automatically)
./dsa test 1
./dsa test fibonacci

# Run interactively with manual input
./dsa interactive 1

# Or use the CLI directly
python -m src.dsa_project.cli --help
```

For detailed information about the Codeforces-style testing framework, see [CODEFORCES_TESTING.md](CODEFORCES_TESTING.md).

## Environment Variables

Copy `.env.example` to `.env` and configure your environment variables:

```bash
cp .env.example .env
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linting (`pytest && black . && flake8 .`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

If you encounter any issues or have questions, please open an issue on GitHub. 