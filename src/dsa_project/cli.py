"""
Command-line interface for the Codeforces-style testing framework.
"""

import argparse
import sys
import time
from pathlib import Path
from typing import List

from .testing import CodeforcesTester


def get_problem_by_index(tester: CodeforcesTester, index: int) -> str:
    """Get problem name by index (1-based)."""
    problems = tester.list_problems()
    if not problems:
        raise ValueError("No problems found")
    
    if index < 1 or index > len(problems):
        raise ValueError(f"Invalid problem index {index}. Available: 1-{len(problems)}")
    
    return problems[index - 1]


def get_first_solution(tester: CodeforcesTester, problem: str) -> str:
    """Get the first (and only) solution for a problem."""
    solutions = tester.list_solutions(problem)
    if not solutions:
        raise ValueError(f"No solutions found for problem '{problem}'")
    
    return solutions[0]


def create_problem_command(args):
    """Create a new problem."""
    tester = CodeforcesTester()
    
    # Get existing problems to determine next index
    existing_problems = tester.list_problems()
    next_index = len(existing_problems) + 1
    
    # Create indexed problem name
    indexed_name = f"{next_index:02d}_{args.name}"
    
    problem_dir = tester.create_problem(indexed_name)
    print(f"Created problem '{indexed_name}' at {problem_dir}")
    print(f"Add test cases with: python -m src.dsa_project.cli add-test {indexed_name} <test_name> <input> <output>")


def add_test_command(args):
    """Add a test case to a problem."""
    tester = CodeforcesTester()
    
    try:
        tester.add_test_case(args.problem, args.test_name, args.input, args.output)
        print(f"Added test case '{args.test_name}' to problem '{args.problem}'")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def list_problems_command(args):
    """List all problems."""
    tester = CodeforcesTester()
    problems = tester.list_problems()
    
    if not problems:
        print("No problems found.")
        print("Create a problem with: python -m src.dsa_project.cli create <problem_name>")
        return
    
    print("Available problems:")
    for i, problem in enumerate(problems, 1):
        solutions = tester.list_solutions(problem)
        solution_count = len(solutions)
        print(f"  {i}. {problem} ({solution_count} solutions)")
        
        if args.verbose and solutions:
            print(f"     Solutions: {', '.join(solutions)}")


def list_solutions_command(args):
    """List solutions for a problem."""
    tester = CodeforcesTester()
    
    try:
        solutions = tester.list_solutions(args.problem)
        if not solutions:
            print(f"No solutions found for problem '{args.problem}'")
            return
        
        print(f"Solutions for problem '{args.problem}':")
        for i, solution in enumerate(solutions, 1):
            print(f"  {i}. {solution}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def test_command(args):
    """Test a solution."""
    tester = CodeforcesTester()
    
    try:
        # Get problem by index if provided, otherwise use name
        if args.problem.isdigit():
            problem = get_problem_by_index(tester, int(args.problem))
        else:
            problem = args.problem
        
        # Always use the first solution
        solution = get_first_solution(tester, problem)
        
        print(f"Testing problem '{problem}' with solution '{solution}'")
        result = tester.test_solution(problem, solution, verbose=not args.quiet)
        
        if result.get("success"):
            print(f"\n🎉 All tests passed!")
        else:
            print(f"\n❌ Some tests failed!")
            if not args.quiet:
                print(f"Passed: {result['passed']}/{result['total']}")
                print(f"Total time: {result['total_time']:.3f}s")
                print(f"Average time: {result['average_time']:.3f}s per test")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def run_command(args):
    """Run a solution with custom input."""
    tester = CodeforcesTester()
    
    try:
        # Get problem by index if provided, otherwise use name
        if args.problem.isdigit():
            problem = get_problem_by_index(tester, int(args.problem))
        else:
            problem = args.problem
        
        # Always use the first solution
        solution = get_first_solution(tester, problem)
        
        solve_func = tester.load_solution(problem, solution)
        
        if args.input_file:
            with open(args.input_file, 'r') as f:
                input_data = f.read()
        else:
            print("Enter input (press Ctrl+D or Ctrl+Z when done):")
            input_data = sys.stdin.read()
        
        output = solve_func(input_data)
        print("Output:")
        print(output)
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def interactive_command(args):
    """Run a solution interactively with manual input."""
    tester = CodeforcesTester()
    
    try:
        # Get problem by index if provided, otherwise use name
        if args.problem.isdigit():
            problem = get_problem_by_index(tester, int(args.problem))
        else:
            problem = args.problem
        
        # Always use the first solution
        solution = get_first_solution(tester, problem)
        
        solve_func = tester.load_solution(problem, solution)
        
        print(f"🧪 Interactive mode for problem '{problem}' with solution '{solution}'")
        print("Enter your input below. Press Enter twice to run, or Ctrl+C to exit.")
        print("-" * 50)
        
        while True:
            try:
                print("\n📝 Input:")
                lines = []
                while True:
                    try:
                        line = input()
                        lines.append(line)
                    except EOFError:
                        break
                    except KeyboardInterrupt:
                        print("\n👋 Goodbye!")
                        return
                
                if not lines:
                    print("No input provided. Try again.")
                    continue
                
                input_data = '\n'.join(lines)
                
                print("\n⚡ Processing...")
                start_time = time.time()
                output = solve_func(input_data)
                end_time = time.time()
                
                print(f"\n📤 Output (took {end_time - start_time:.3f}s):")
                print(output)
                print("-" * 50)
                
                if not args.loop:
                    break
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                if not args.loop:
                    break
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def create_solution_template_command(args):
    """Create a solution template."""
    tester = CodeforcesTester()
    problem_dir = tester.problems_dir / args.problem
    
    if not problem_dir.exists():
        print(f"Error: Problem '{args.problem}' does not exist")
        sys.exit(1)
    
    solutions_dir = problem_dir / "solutions"
    solutions_dir.mkdir(exist_ok=True)
    
    template_content = f'''class {args.solution_name}:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Solve the {args.problem} problem.
        
        Args:
            input_data: Input data as string
            
        Returns:
            Output as string
        """
        # TODO: Implement your solution here
        lines = input_data.strip().split('\\n')
        
        # Example: parse first line as integers
        # n, m = map(int, lines[0].split())
        
        # Example: process remaining lines
        # for line in lines[1:]:
        #     # Process each line
        #     pass
        
        # Return the result
        return "TODO: Implement solution"
'''
    
    solution_file = solutions_dir / f"{args.solution_name}.py"
    with open(solution_file, 'w') as f:
        f.write(template_content)
    
    print(f"Created solution template: {solution_file}")
    print(f"Test it with: python -m src.dsa_project.cli test {args.problem} {args.solution_name}")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Codeforces-style testing framework for DSA problems",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Create a new problem (automatically indexed)
  python -m src.dsa_project.cli create fibonacci
  
  # Add a test case
  python -m src.dsa_project.cli add-test 01_fibonacci test1 "5" "5"
  
  # Create a solution template
  python -m src.dsa_project.cli create-solution fibonacci my_solution
  
  # Test a solution (uses first solution automatically)
  python -m src.dsa_project.cli test 1
  python -m src.dsa_project.cli test fibonacci
  
  # Run with custom input
  python -m src.dsa_project.cli run 1 -i input.txt
  
  # Run interactively with manual input
  python -m src.dsa_project.cli interactive 1
  
  # List all problems
  python -m src.dsa_project.cli list-problems
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Create problem command
    create_parser = subparsers.add_parser('create', help='Create a new problem')
    create_parser.add_argument('name', help='Name of the problem')
    create_parser.set_defaults(func=create_problem_command)
    
    # Add test case command
    add_test_parser = subparsers.add_parser('add-test', help='Add a test case to a problem')
    add_test_parser.add_argument('problem', help='Name of the problem')
    add_test_parser.add_argument('test_name', help='Name of the test case')
    add_test_parser.add_argument('input', help='Input data')
    add_test_parser.add_argument('output', help='Expected output')
    add_test_parser.set_defaults(func=add_test_command)
    
    # List problems command
    list_problems_parser = subparsers.add_parser('list-problems', help='List all problems')
    list_problems_parser.add_argument('-v', '--verbose', action='store_true', 
                                    help='Show detailed information')
    list_problems_parser.set_defaults(func=list_problems_command)
    
    # List solutions command
    list_solutions_parser = subparsers.add_parser('list-solutions', help='List solutions for a problem')
    list_solutions_parser.add_argument('problem', help='Name of the problem')
    list_solutions_parser.set_defaults(func=list_solutions_command)
    
    # Test command
    test_parser = subparsers.add_parser('test', help='Test a solution')
    test_parser.add_argument('problem', help='Name or index of the problem')
    test_parser.add_argument('solution', nargs='?', help='Name of the solution file (optional, uses first solution)')
    test_parser.add_argument('-q', '--quiet', action='store_true', 
                           help='Suppress detailed output')
    test_parser.set_defaults(func=test_command)
    
    # Run command
    run_parser = subparsers.add_parser('run', help='Run a solution with custom input')
    run_parser.add_argument('problem', help='Name or index of the problem')
    run_parser.add_argument('solution', nargs='?', help='Name of the solution file (optional, uses first solution)')
    run_parser.add_argument('-i', '--input-file', help='Input file (default: stdin)')
    run_parser.set_defaults(func=run_command)
    
    # Interactive command
    interactive_parser = subparsers.add_parser('interactive', help='Run a solution interactively with manual input')
    interactive_parser.add_argument('problem', help='Name or index of the problem')
    interactive_parser.add_argument('solution', nargs='?', help='Name of the solution file (optional, uses first solution)')
    interactive_parser.add_argument('-l', '--loop', action='store_true', 
                                  help='Keep running in a loop (default: run once)')
    interactive_parser.set_defaults(func=interactive_command)
    
    # Create solution template command
    create_solution_parser = subparsers.add_parser('create-solution', 
                                                 help='Create a solution template')
    create_solution_parser.add_argument('problem', help='Name of the problem')
    create_solution_parser.add_argument('solution_name', help='Name of the solution')
    create_solution_parser.set_defaults(func=create_solution_template_command)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    args.func(args)


if __name__ == "__main__":
    main() 