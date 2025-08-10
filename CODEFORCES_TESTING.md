# Codeforces-Style Testing Framework

This project includes a Codeforces-style testing framework that allows you to create problems with input/output test cases and automatically test your solutions against them.

## 🎯 Features

- **Problem Management**: Create and organize coding problems
- **Test Case Management**: Add multiple input/output test cases per problem
- **Automatic Testing**: Test solutions against all test cases automatically
- **Performance Measurement**: Track execution time for each test case
- **CLI Interface**: Easy-to-use command-line tools
- **Solution Templates**: Generate solution templates automatically

## 📁 Project Structure

```
problems/
├── problem_name/
│   ├── input/           # Input test case files (.txt)
│   ├── output/          # Expected output files (.txt)
│   ├── solutions/       # Solution implementations (.py)
│   └── README.md        # Problem description
```

## 🚀 Quick Start

### 1. Create Example Problems

```bash
# Create example problems to get started
make cf-examples

# Or use the CLI directly
python examples/create_example_problems.py
```

### 2. List Available Problems

```bash
# List all problems
make cf-list

# Or use the CLI
python -m src.dsa_project.cli list-problems -v
```

### 3. Test a Solution

```bash
# Test a solution
make cf-test PROBLEM=fibonacci SOLUTION=fibonacci_solution

# Or use the CLI
python -m src.dsa_project.cli test fibonacci fibonacci_solution
```

## 📋 Creating Your Own Problems

### 1. Create a New Problem

```bash
# Using Makefile
make cf-create PROBLEM=my_problem

# Using CLI
python -m src.dsa_project.cli create my_problem
```

This creates the directory structure:
```
problems/my_problem/
├── input/
├── output/
├── solutions/
└── README.md
```

### 2. Add Test Cases

```bash
# Add test cases
python -m src.dsa_project.cli add-test my_problem test1 "5" "25"
python -m src.dsa_project.cli add-test my_problem test2 "10" "100"
python -m src.dsa_project.cli add-test my_problem test3 "0" "0"
```

### 3. Create a Solution Template

```bash
# Create a solution template
python -m src.dsa_project.cli create-solution my_problem my_solution
```

This creates `problems/my_problem/solutions/my_solution.py` with a template:

```python
class MySolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Solve the my_problem problem.
        
        Args:
            input_data: Input data as string
            
        Returns:
            Output as string
        """
        # TODO: Implement your solution here
        lines = input_data.strip().split('\n')
        
        # Example: parse first line as integers
        # n, m = map(int, lines[0].split())
        
        # Example: process remaining lines
        # for line in lines[1:]:
        #     # Process each line
        #     pass
        
        # Return the result
        return "TODO: Implement solution"
```

### 4. Implement Your Solution

Edit the solution file and implement the `solve` method:

```python
class MySolution:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Calculate the square of a number.
        """
        n = int(input_data.strip())
        return str(n * n)
```

### 5. Test Your Solution

```bash
# Test your solution
python -m src.dsa_project.cli test my_problem my_solution
```

## 🔧 CLI Commands

### Problem Management

```bash
# Create a new problem
python -m src.dsa_project.cli create <problem_name>

# List all problems
python -m src.dsa_project.cli list-problems [-v]

# List solutions for a problem
python -m src.dsa_project.cli list-solutions <problem_name>
```

### Test Case Management

```bash
# Add a test case
python -m src.dsa_project.cli add-test <problem> <test_name> <input> <output>

# Example:
python -m src.dsa_project.cli add-test fibonacci test1 "5" "5"
```

### Solution Management

```bash
# Create a solution template
python -m src.dsa_project.cli create-solution <problem> <solution_name>

# Test a solution
python -m src.dsa_project.cli test <problem> <solution> [-q]

# Run a solution with custom input
python -m src.dsa_project.cli run <problem> <solution> [-i input_file]
```

## 📝 Solution Format

All solutions must follow this format:

```python
class YourSolutionName:
    @staticmethod
    def solve(input_data: str) -> str:
        """
        Solve the problem.
        
        Args:
            input_data: Input data as string
            
        Returns:
            Output as string
        """
        # Your implementation here
        return "your_output"
```

### Key Requirements:

1. **Class Name**: Can be any valid Python class name
2. **Static Method**: Must have a static method called `solve`
3. **Input**: Takes a string containing the input data
4. **Output**: Returns a string containing the output
5. **File Name**: Must end with `.py`

## 🧪 Example Problems

The framework comes with several example problems:

### 1. Fibonacci
- **Problem**: Calculate the nth Fibonacci number
- **Input**: A single integer n
- **Output**: The nth Fibonacci number
- **Test**: `python -m src.dsa_project.cli test fibonacci fibonacci_solution`

### 2. Array Sum
- **Problem**: Calculate the sum of an array
- **Input**: First line contains n, second line contains n space-separated integers
- **Output**: The sum of the array
- **Test**: `python -m src.dsa_project.cli test array_sum array_sum_solution`

### 3. Palindrome
- **Problem**: Check if a string is a palindrome
- **Input**: A string
- **Output**: "YES" if palindrome, "NO" otherwise
- **Test**: `python -m src.dsa_project.cli test palindrome palindrome_solution`

### 4. Sort Array
- **Problem**: Sort an array in ascending order
- **Input**: First line contains n, second line contains n space-separated integers
- **Output**: Space-separated sorted integers
- **Test**: `python -m src.dsa_project.cli test sort_array sort_array_solution`

## 🔍 Testing Details

### Test Results

When you run a test, you'll see output like:

```
Testing solution 'fibonacci_solution' for problem 'fibonacci'
Found 10 test cases
--------------------------------------------------
test1: ✓ PASS (0.001s)
test2: ✓ PASS (0.001s)
test3: ✓ PASS (0.001s)
test4: ✓ PASS (0.001s)
test5: ✓ PASS (0.001s)
test6: ✓ PASS (0.001s)
test7: ✓ PASS (0.001s)
test8: ✓ PASS (0.001s)
test9: ✓ PASS (0.001s)
test10: ✓ PASS (0.001s)
--------------------------------------------------
Results: 10/10 tests passed
Total time: 0.010s
Average time: 0.001s per test

🎉 All tests passed!
```

### Failed Tests

If a test fails, you'll see:

```
test1: ✗ FAIL (0.001s)
  Expected: '5'
  Got:      '25'
```

### Error Handling

If your solution throws an exception:

```
test1: ✗ FAIL (0.001s)
  Expected: '5'
  Got:      ''
  Error:    Error: division by zero
Traceback (most recent call last):
  File "...", line 123, in solve
    result = 10 / 0
ZeroDivisionError: division by zero
```

## 🛠️ Advanced Usage

### Custom Input Testing

Test your solution with custom input:

```bash
# Interactive input
python -m src.dsa_project.cli run fibonacci fibonacci_solution
# Then type your input and press Ctrl+D (Unix) or Ctrl+Z (Windows)

# From file
echo "7" > input.txt
python -m src.dsa_project.cli run fibonacci fibonacci_solution -i input.txt
```

### Multiple Solutions

You can create multiple solutions for the same problem:

```bash
python -m src.dsa_project.cli create-solution fibonacci solution1
python -m src.dsa_project.cli create-solution fibonacci solution2
python -m src.dsa_project.cli create-solution fibonacci solution3
```

### Complex Input Formats

For problems with complex input formats:

```python
class ComplexSolution:
    @staticmethod
    def solve(input_data: str) -> str:
        lines = input_data.strip().split('\n')
        
        # Parse first line: n m
        n, m = map(int, lines[0].split())
        
        # Parse second line: array of n integers
        array = list(map(int, lines[1].split()))
        
        # Parse remaining m lines: queries
        queries = []
        for i in range(2, 2 + m):
            queries.append(lines[i])
        
        # Your solution logic here
        result = []
        for query in queries:
            # Process each query
            result.append("answer")
        
        return '\n'.join(result)
```

## 🎯 Best Practices

### 1. Test Case Design

- **Edge Cases**: Include edge cases (empty input, single element, large numbers)
- **Corner Cases**: Test boundary conditions
- **Multiple Formats**: Test different input formats if applicable
- **Performance**: Include large test cases to test performance

### 2. Solution Implementation

- **Error Handling**: Handle invalid input gracefully
- **Performance**: Optimize for large inputs
- **Readability**: Write clear, well-documented code
- **Testing**: Test your solution manually before running the framework

### 3. Problem Organization

- **Clear Description**: Write clear problem descriptions in README.md
- **Consistent Format**: Use consistent input/output formats
- **Good Examples**: Provide good example test cases

## 🐛 Troubleshooting

### Common Issues

1. **"No solution class found"**
   - Make sure your solution file contains a class
   - The class should not be named "Solution"

2. **"Solution class must have a static 'solve' method"**
   - Ensure your class has a static method named `solve`
   - The method should take `input_data: str` and return `str`

3. **"Problem does not exist"**
   - Check the problem name spelling
   - Use `python -m src.dsa_project.cli list-problems` to see available problems

4. **"No output file for test case"**
   - Make sure you have corresponding output files for each input file
   - Input and output files should have the same name (except extension)

### Getting Help

```bash
# Show CLI help
python -m src.dsa_project.cli --help

# Show specific command help
python -m src.dsa_project.cli create --help
python -m src.dsa_project.cli test --help
```

## 🎉 Example Workflow

Here's a complete example of creating and solving a problem:

```bash
# 1. Create a problem
python -m src.dsa_project.cli create square_number

# 2. Add test cases
python -m src.dsa_project.cli add-test square_number test1 "5" "25"
python -m src.dsa_project.cli add-test square_number test2 "10" "100"
python -m src.dsa_project.cli add-test square_number test3 "0" "0"
python -m src.dsa_project.cli add-test square_number test4 "-3" "9"

# 3. Create a solution template
python -m src.dsa_project.cli create-solution square_number my_solution

# 4. Edit the solution file and implement the logic
# Edit: problems/square_number/solutions/my_solution.py

# 5. Test the solution
python -m src.dsa_project.cli test square_number my_solution
```

This framework provides a complete Codeforces-style testing environment for practicing DSA problems with automatic testing and performance measurement! 