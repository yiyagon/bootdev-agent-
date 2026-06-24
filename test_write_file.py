from functions.write_file import write_file

# Test 1: Writing to existing file in calculator
result1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(result1)

# Test 2: Writing to nested file in calculator/pkg
result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(result2)

# Test 3: Attempting to write outside working directory
result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(result3)
