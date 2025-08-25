file = open('newFile.pdf', 'w')
content ="Hello World, amazing\n"

file.write(content.upper())

# file = open('newFile.pdf', 'r')
# data = file.readlines()
# print(data)

# file = open('newFile.pdf', 'a')
# file.write("come to my party")



# Error handling with try-except
# file =  open('newFile.pdf', 'r')
# content = file.read()
# print(content)

try:
    file =  open('newFile', 'r')
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found")
finally:
    print("File operation completed")
    file.close()