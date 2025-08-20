# Error Handling

filename = input("Enter the filename to read: ")

try:
    file = open(filename, "r")
    content = file.read()
    file.close()

    # Show file content in uppercase
    print("File content in UPPERCASE:\n", content.upper())

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
