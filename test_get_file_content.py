from functions.get_file_content import get_file_content

# Test 1: Large lorem file
result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

# Test 2: Smaller files
print("\nget_file_content('calculator', 'main.py'):")
print(get_file_content("calculator", "main.py"))

print("\nget_file_content('calculator', 'pkg/calculator.py'):")
print(get_file_content("calculator", "pkg/calculator.py"))

# Test 3: Outside root
print("\nget_file_content('calculator', '/bin/cat'):")
print(get_file_content("calculator", "/bin/cat"))

# Test 4: Nonexistent file
print("\nget_file_content('calculator', 'pkg/does_not_exist.py'):")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
