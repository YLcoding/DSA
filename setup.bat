@echo off
echo Setting up DSA Project development environment...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please install Python 3.11 or higher from https://python.org
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python found. Creating virtual environment...
python -m venv .venv

if %errorlevel% neq 0 (
    echo Failed to create virtual environment.
    pause
    exit /b 1
)

echo Virtual environment created successfully.
echo.
echo To activate the environment, run:
echo   .venv\Scripts\activate
echo.
echo Then install dependencies:
echo   pip install -e ".[dev]"
echo.
echo And set up pre-commit hooks:
echo   pre-commit install
echo.
pause 