#!/usr/bin/env python3
"""
Script to create example problems for the Codeforces-style testing framework.
"""

import sys
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from dsa_project.testing import CodeforcesTester


def create_fibonacci_problem(tester: CodeforcesTester):
    """Create a Fibonacci problem."""
    problem_name = "fibonacci"
    tester.create_problem(problem_name)
    
    # Add test cases
    test_cases = [
        ("test1", "0", "0"),
        ("test2", "1", "1"),
        ("test3", "2", "1"),
        ("test4", "3", "2"),
        ("test5", "4", "3"),
        ("test6", "5", "5"),
        ("test7", "6", "8"),
        ("test8", "7", "13"),
        ("test9", "8", "21"),
        ("test10", "10", "55"),
    ]
    
    for test_name, input_data, expected_output in test_cases:
        tester.add_test_case(problem_name, test_name, input_data, expected_output)
    
    # Create solution
    solution_content = '''class FibonacciSolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Calculate the nth Fibonacci number.
        
        Args:
            input_data: A single integer n
            
        Returns:
            The nth Fibonacci number
        """
        n = int(input_data.strip())
        
        if n <= 1:
            return str(n)
        
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        
        return str(b)
'''
    
    solution_file = tester.problems_dir / problem_name / "solutions" / "fibonacci_solution.py"
    with open(solution_file, "w") as f:
        f.write(solution_content)
    
    print(f"Created Fibonacci problem with {len(test_cases)} test cases")


def create_array_sum_problem(tester: CodeforcesTester):
    """Create an array sum problem."""
    problem_name = "array_sum"
    tester.create_problem(problem_name)
    
    # Add test cases
    test_cases = [
        ("test1", "3\n1 2 3", "6"),
        ("test2", "5\n1 2 3 4 5", "15"),
        ("test3", "1\n42", "42"),
        ("test4", "4\n-1 -2 -3 -4", "-10"),
        ("test5", "3\n0 0 0", "0"),
        ("test6", "2\n1000000 2000000", "3000000"),
    ]
    
    for test_name, input_data, expected_output in test_cases:
        tester.add_test_case(problem_name, test_name, input_data, expected_output)
    
    # Create solution
    solution_content = '''class ArraySumSolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Calculate the sum of an array.
        
        Args:
            input_data: First line contains n, second line contains n space-separated integers
            
        Returns:
            The sum of the array
        """
        lines = input_data.strip().split('\\n')
        n = int(lines[0])
        numbers = list(map(int, lines[1].split()))
        
        return str(sum(numbers))
'''
    
    solution_file = tester.problems_dir / problem_name / "solutions" / "array_sum_solution.py"
    with open(solution_file, "w") as f:
        f.write(solution_content)
    
    print(f"Created Array Sum problem with {len(test_cases)} test cases")


def create_palindrome_problem(tester: CodeforcesTester):
    """Create a palindrome problem."""
    problem_name = "palindrome"
    tester.create_problem(problem_name)
    
    # Add test cases
    test_cases = [
        ("test1", "racecar", "YES"),
        ("test2", "hello", "NO"),
        ("test3", "anna", "YES"),
        ("test4", "a", "YES"),
        ("test5", "ab", "NO"),
        ("test6", "level", "YES"),
        ("test7", "python", "NO"),
        ("test8", "deed", "YES"),
    ]
    
    for test_name, input_data, expected_output in test_cases:
        tester.add_test_case(problem_name, test_name, input_data, expected_output)
    
    # Create solution
    solution_content = '''class PalindromeSolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Check if a string is a palindrome.
        
        Args:
            input_data: A string to check
            
        Returns:
            "YES" if palindrome, "NO" otherwise
        """
        s = input_data.strip()
        return "YES" if s == s[::-1] else "NO"
'''
    
    solution_file = tester.problems_dir / problem_name / "solutions" / "palindrome_solution.py"
    with open(solution_file, "w") as f:
        f.write(solution_content)
    
    print(f"Created Palindrome problem with {len(test_cases)} test cases")


def create_sorting_problem(tester: CodeforcesTester):
    """Create a sorting problem."""
    problem_name = "sort_array"
    tester.create_problem(problem_name)
    
    # Add test cases
    test_cases = [
        ("test1", "3\n3 1 2", "1 2 3"),
        ("test2", "5\n5 4 3 2 1", "1 2 3 4 5"),
        ("test3", "1\n42", "42"),
        ("test4", "4\n1 1 1 1", "1 1 1 1"),
        ("test5", "3\n-5 0 5", "-5 0 5"),
    ]
    
    for test_name, input_data, expected_output in test_cases:
        tester.add_test_case(problem_name, test_name, input_data, expected_output)
    
    # Create solution
    solution_content = '''class SortArraySolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Sort an array in ascending order.
        
        Args:
            input_data: First line contains n, second line contains n space-separated integers
            
        Returns:
            Space-separated sorted integers
        """
        lines = input_data.strip().split('\\n')
        n = int(lines[0])
        numbers = list(map(int, lines[1].split()))
        
        sorted_numbers = sorted(numbers)
        return ' '.join(map(str, sorted_numbers))
'''
    
    solution_file = tester.problems_dir / problem_name / "solutions" / "sort_array_solution.py"
    with open(solution_file, "w") as f:
        f.write(solution_content)
    
    print(f"Created Sort Array problem with {len(test_cases)} test cases")


def main():
    """Create all example problems."""
    print("Creating example problems for Codeforces-style testing...")
    
    tester = CodeforcesTester()
    
    # Create example problems
    create_fibonacci_problem(tester)
    create_array_sum_problem(tester)
    create_palindrome_problem(tester)
    create_sorting_problem(tester)
    
    print("\nAll example problems created successfully!")
    print("\nYou can now test them using:")
    print("  python -m src.dsa_project.cli list-problems")
    print("  python -m src.dsa_project.cli test fibonacci fibonacci_solution")
    print("  python -m src.dsa_project.cli test array_sum array_sum_solution")
    print("  python -m src.dsa_project.cli test palindrome palindrome_solution")
    print("  python -m src.dsa_project.cli test sort_array sort_array_solution")


if __name__ == "__main__":
    main() 