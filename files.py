# Open file for reading
file = open("input.txt", "r")
content = file.read()
file.close()  # close after reading

# Modify content: make it uppercase
modified_content = content.upper()

# Open file for writing
tfile = open("output.txt", "w")
tfile.write(modified_content)
tfile.close()  # close after writing

# Print modified content
print(modified_content)




