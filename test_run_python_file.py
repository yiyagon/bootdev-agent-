from functions.run_python_file import run_python_file

# Test 1: Run calculator main.py (usage instructions)
print(run_python_file("calculator", "main.py"))

# Test 2: Run calculator main.py with an expression
print(run_python_file("calculator", "main.py", ["3 + 5"]))

# Test 3: Run calculator tests.py
print(run_python_file("calculator", "tests.py"))

# Test 4: Attempt to run outside working directory
print(run_python_file("calculator", "../main.py"))

# Test 5: Attempt to run nonexistent file
print(run_python_file("calculator", "nonexistent.py"))

# Test 6: Attempt to run non-Python file
print(run_python_file("calculator", "lorem.txt"))
