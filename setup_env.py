#!/usr/bin/env python3
"""
Setup script for the DSA Project development environment.
This script helps you set up a Python virtual environment and install dependencies.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path


def run_command(command, check=True):
    """Run a shell command and return the result."""
    print(f"Running: {command}")
    try:
        result = subprocess.run(
            command, shell=True, check=check, capture_output=True, text=True
        )
        if result.stdout:
            print(result.stdout)
        return result
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {e}")
        if e.stderr:
            print(f"Error output: {e.stderr}")
        return e


def check_python_version():
    """Check if Python version is 3.11 or higher."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 11):
        print("❌ Python 3.11 or higher is required!")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True


def create_virtual_environment():
    """Create a virtual environment."""
    venv_path = Path(".venv")
    
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return True
    
    print("Creating virtual environment...")
    result = run_command("python -m venv .venv")
    if result.returncode == 0:
        print("✅ Virtual environment created successfully")
        return True
    else:
        print("❌ Failed to create virtual environment")
        return False


def get_activate_command():
    """Get the appropriate activation command for the current platform."""
    system = platform.system().lower()
    
    if system == "windows":
        return ".venv\\Scripts\\activate"
    else:
        return "source .venv/bin/activate"


def install_dependencies():
    """Install project dependencies."""
    print("Installing dependencies...")
    
    # Upgrade pip first
    run_command("python -m pip install --upgrade pip")
    
    # Install the project in editable mode with dev dependencies
    result = run_command("pip install -e '.[dev]'")
    if result.returncode == 0:
        print("✅ Dependencies installed successfully")
        return True
    else:
        print("❌ Failed to install dependencies")
        return False


def setup_pre_commit():
    """Set up pre-commit hooks."""
    print("Setting up pre-commit hooks...")
    result = run_command("pre-commit install")
    if result.returncode == 0:
        print("✅ Pre-commit hooks installed successfully")
        return True
    else:
        print("❌ Failed to install pre-commit hooks")
        return False


def run_tests():
    """Run the test suite to verify installation."""
    print("Running tests to verify installation...")
    result = run_command("pytest -v")
    if result.returncode == 0:
        print("✅ All tests passed!")
        return True
    else:
        print("❌ Some tests failed")
        return False


def main():
    """Main setup function."""
    print("🚀 Setting up DSA Project development environment...")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Get activation command
    activate_cmd = get_activate_command()
    
    print("\n📋 Next steps:")
    print("1. Activate the virtual environment:")
    print(f"   {activate_cmd}")
    print("\n2. Install dependencies:")
    print("   pip install -e '.[dev]'")
    print("\n3. Set up pre-commit hooks:")
    print("   pre-commit install")
    print("\n4. Run tests:")
    print("   pytest")
    print("\n5. Start coding!")
    
    # Ask if user wants to continue with automatic setup
    response = input("\n🤔 Would you like to continue with automatic setup? (y/n): ")
    if response.lower() in ['y', 'yes']:
        # Install dependencies
        if not install_dependencies():
            sys.exit(1)
        
        # Set up pre-commit
        setup_pre_commit()
        
        # Run tests
        run_tests()
        
        print("\n🎉 Setup complete!")
        print("\nTo activate the environment, run:")
        print(f"   {activate_cmd}")
        print("\nTo run the project:")
        print("   python -m src.dsa_project.core")
    else:
        print("\n📝 Manual setup instructions:")
        print("1. Activate the virtual environment")
        print("2. Run: pip install -e '.[dev]'")
        print("3. Run: pre-commit install")
        print("4. Run: pytest")


if __name__ == "__main__":
    main() 