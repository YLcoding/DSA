"""
DSA Project - A modern Python development environment for Data Structures and Algorithms.
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from .core import *
from .testing import CodeforcesTester, TestCase, TestResult

__all__ = [
    "__version__", 
    "__author__", 
    "__email__",
    "CodeforcesTester",
    "TestCase", 
    "TestResult"
] 