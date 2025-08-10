"""
Codeforces-style testing framework for DSA problems.
"""

import os
import sys
import time
import traceback
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Type
from dataclasses import dataclass
import importlib.util
import subprocess


@dataclass
class TestCase:
    """Represents a single test case with input and expected output."""
    name: str
    input_data: str
    expected_output: str
    input_file: Path
    output_file: Path


@dataclass
class TestResult:
    """Represents the result of running a test case."""
    test_case: TestCase
    success: bool
    actual_output: str
    expected_output: str
    execution_time: float
    error_message: Optional[str] = None


class CodeforcesTester:
    """Main testing framework for Codeforces-style problems."""
    
    def __init__(self, problems_dir: str = "problems"):
        """
        Initialize the tester.
        
        Args:
            problems_dir: Directory containing problem folders
        """
        self.problems_dir = Path(problems_dir)
        self.problems_dir.mkdir(exist_ok=True)
    
    def create_problem(self, problem_name: str) -> Path:
        """
        Create a new problem directory structure.
        
        Args:
            problem_name: Name of the problem
            
        Returns:
            Path to the created problem directory
        """
        problem_dir = self.problems_dir / problem_name
        problem_dir.mkdir(exist_ok=True)
        
        # Create subdirectories
        (problem_dir / "input").mkdir(exist_ok=True)
        (problem_dir / "output").mkdir(exist_ok=True)
        (problem_dir / "solutions").mkdir(exist_ok=True)
        
        # Create README
        readme_content = f"""# {problem_name}

## Problem Description
[Add your problem description here]

## Input Format
[Describe input format]

## Output Format
[Describe output format]

## Example
Input:
```
[Add example input]
```

Output:
```
[Add example output]
```

## Test Cases
- test1.txt / test1.txt
- test2.txt / test2.txt
- [Add more test cases as needed]

## Solutions
Place your solution classes in the solutions/ directory.
Each solution should have a static method called `solve(input_data: str) -> str`.
"""
        
        with open(problem_dir / "README.md", "w") as f:
            f.write(readme_content)
        
        return problem_dir
    
    def add_test_case(self, problem_name: str, test_name: str, 
                      input_data: str, expected_output: str) -> None:
        """
        Add a test case to a problem.
        
        Args:
            problem_name: Name of the problem
            test_name: Name of the test case
            input_data: Input data as string
            expected_output: Expected output as string
        """
        problem_dir = self.problems_dir / problem_name
        if not problem_dir.exists():
            raise ValueError(f"Problem '{problem_name}' does not exist")
        
        input_file = problem_dir / "input" / f"{test_name}.txt"
        output_file = problem_dir / "output" / f"{test_name}.txt"
        
        with open(input_file, "w") as f:
            f.write(input_data)
        
        with open(output_file, "w") as f:
            f.write(expected_output)
    
    def load_test_cases(self, problem_name: str) -> List[TestCase]:
        """
        Load all test cases for a problem.
        
        Args:
            problem_name: Name of the problem
            
        Returns:
            List of test cases
        """
        problem_dir = self.problems_dir / problem_name
        if not problem_dir.exists():
            raise ValueError(f"Problem '{problem_name}' does not exist")
        
        input_dir = problem_dir / "input"
        output_dir = problem_dir / "output"
        
        test_cases = []
        
        for input_file in input_dir.glob("*.txt"):
            test_name = input_file.stem
            output_file = output_dir / f"{test_name}.txt"
            
            if not output_file.exists():
                print(f"Warning: No output file for test case '{test_name}'")
                continue
            
            with open(input_file, "r") as f:
                input_data = f.read()
            
            with open(output_file, "r") as f:
                expected_output = f.read()
            
            test_cases.append(TestCase(
                name=test_name,
                input_data=input_data,
                expected_output=expected_output,
                input_file=input_file,
                output_file=output_file
            ))
        
        return test_cases
    
    def load_solution(self, problem_name: str, solution_name: str) -> Callable[[str], str]:
        """
        Load a solution class from the solutions directory.
        
        Args:
            problem_name: Name of the problem
            solution_name: Name of the solution file (without .py)
            
        Returns:
            The solve function from the solution
        """
        problem_dir = self.problems_dir / problem_name
        solution_file = problem_dir / "solutions" / f"{solution_name}.py"
        
        if not solution_file.exists():
            raise ValueError(f"Solution file '{solution_file}' does not exist")
        
        # Load the module
        spec = importlib.util.spec_from_file_location(solution_name, solution_file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        # Find the solution class (assume it's the only class in the file)
        solution_class = None
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if isinstance(attr, type) and attr_name != "Solution":
                solution_class = attr
                break
        
        if solution_class is None:
            raise ValueError("No solution class found in the file")
        
        # Check if it has a solve method
        if not hasattr(solution_class, "solve"):
            raise ValueError("Solution class must have a static 'solve' method")
        
        return solution_class.solve
    
    def normalize_output(self, output: str) -> str:
        """
        Normalize output for comparison (remove extra whitespace, etc.).
        
        Args:
            output: Output string to normalize
            
        Returns:
            Normalized output string
        """
        # Remove trailing whitespace from each line
        lines = [line.rstrip() for line in output.splitlines()]
        # Remove empty lines from the end
        while lines and not lines[-1]:
            lines.pop()
        return "\n".join(lines)
    
    def run_test_case(self, test_case: TestCase, 
                     solve_func: Callable[[str], str]) -> TestResult:
        """
        Run a single test case.
        
        Args:
            test_case: Test case to run
            solve_func: Solution function
            
        Returns:
            Test result
        """
        start_time = time.time()
        error_message = None
        actual_output = ""
        
        try:
            actual_output = solve_func(test_case.input_data)
            actual_output = self.normalize_output(actual_output)
            expected_output = self.normalize_output(test_case.expected_output)
            success = actual_output == expected_output
        except Exception as e:
            success = False
            error_message = f"Error: {str(e)}\n{traceback.format_exc()}"
        
        execution_time = time.time() - start_time
        
        return TestResult(
            test_case=test_case,
            success=success,
            actual_output=actual_output,
            expected_output=test_case.expected_output,
            execution_time=execution_time,
            error_message=error_message
        )
    
    def test_solution(self, problem_name: str, solution_name: str, 
                     verbose: bool = True) -> Dict[str, Any]:
        """
        Test a solution against all test cases for a problem.
        
        Args:
            problem_name: Name of the problem
            solution_name: Name of the solution file
            verbose: Whether to print detailed results
            
        Returns:
            Dictionary with test results summary
        """
        try:
            test_cases = self.load_test_cases(problem_name)
            solve_func = self.load_solution(problem_name, solution_name)
        except Exception as e:
            print(f"Error loading test cases or solution: {e}")
            return {"success": False, "error": str(e)}
        
        if verbose:
            print(f"Testing solution '{solution_name}' for problem '{problem_name}'")
            print(f"Found {len(test_cases)} test cases")
            print("-" * 50)
        
        results = []
        passed = 0
        total_time = 0
        
        for test_case in test_cases:
            result = self.run_test_case(test_case, solve_func)
            results.append(result)
            
            if result.success:
                passed += 1
            
            total_time += result.execution_time
            
            if verbose:
                status = "✓ PASS" if result.success else "✗ FAIL"
                print(f"{test_case.name}: {status} ({result.execution_time:.3f}s)")
                
                if not result.success:
                    print(f"  Expected: {repr(result.expected_output)}")
                    print(f"  Got:      {repr(result.actual_output)}")
                    if result.error_message:
                        print(f"  Error:    {result.error_message}")
                    print()
        
        if verbose:
            print("-" * 50)
            print(f"Results: {passed}/{len(test_cases)} tests passed")
            print(f"Total time: {total_time:.3f}s")
            print(f"Average time: {total_time/len(test_cases):.3f}s per test")
        
        return {
            "success": passed == len(test_cases),
            "passed": passed,
            "total": len(test_cases),
            "total_time": total_time,
            "average_time": total_time / len(test_cases) if test_cases else 0,
            "results": results
        }
    
    def list_problems(self) -> List[str]:
        """List all available problems."""
        if not self.problems_dir.exists():
            return []
        
        return [d.name for d in self.problems_dir.iterdir() if d.is_dir()]
    
    def list_solutions(self, problem_name: str) -> List[str]:
        """List all solutions for a problem."""
        problem_dir = self.problems_dir / problem_name
        solutions_dir = problem_dir / "solutions"
        
        if not solutions_dir.exists():
            return []
        
        return [f.stem for f in solutions_dir.glob("*.py")]


def create_sample_problem(tester: CodeforcesTester) -> None:
    """Create a sample problem for demonstration."""
    problem_name = "sum_of_two_numbers"
    
    # Create the problem
    tester.create_problem(problem_name)
    
    # Add test cases
    test_cases = [
        ("test1", "2 3", "5"),
        ("test2", "10 20", "30"),
        ("test3", "-5 7", "2"),
        ("test4", "0 0", "0"),
        ("test5", "1000000 2000000", "3000000"),
    ]
    
    for test_name, input_data, expected_output in test_cases:
        tester.add_test_case(problem_name, test_name, input_data, expected_output)
    
    # Create a sample solution
    solution_content = '''class SumSolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Solve the sum of two numbers problem.
        
        Args:
            input_data: Two space-separated integers
            
        Returns:
            The sum of the two numbers
        """
        a, b = map(int, input_data.strip().split())
        return str(a + b)
'''
    
    solution_file = tester.problems_dir / problem_name / "solutions" / "sum_solution.py"
    with open(solution_file, "w") as f:
        f.write(solution_content)
    
    print(f"Created sample problem '{problem_name}' with 5 test cases")


if __name__ == "__main__":
    # Example usage
    tester = CodeforcesTester()
    
    # Create a sample problem if none exist
    if not tester.list_problems():
        create_sample_problem(tester)
    
    # List available problems
    problems = tester.list_problems()
    print(f"Available problems: {problems}")
    
    if problems:
        # Test the first problem
        problem_name = problems[0]
        solutions = tester.list_solutions(problem_name)
        
        if solutions:
            solution_name = solutions[0]
            print(f"\nTesting {solution_name} for {problem_name}:")
            tester.test_solution(problem_name, solution_name)
        else:
            print(f"No solutions found for {problem_name}") 