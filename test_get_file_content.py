from functions.get_file_content import get_file_content

print("Testing 'calculator' and 'lorem': ")
print(get_file_content("calculator", "lorem.txt"))

print("\n\n\nTesting 'calculator' and 'main.py': ")
print(get_file_content("calculator", "main.py"))

print("\n\n\nTesting 'calculator' and 'pkg/calculator.py': ")
print(get_file_content("calculator", "pkg/calculator.py"))

print("\n\n\nTesting 'calculator' and '/bin/cat': ")
print(get_file_content("calculator", "/bin/cat"))

print("\n\n\nTesting 'calculator' and 'pkg/does_not_exist.py': ")
print(get_file_content("calculator", "pkg/does_not_exist.py"))