# file = open('sample.txt', 'w')
# file.write("Hello World")
# file.close()

#read the file and store all the lines in list
#reverse the list
#write the list back to the file

with open('sample.txt', 'r') as reader:
    content = reader.readlines()
    reversed(content)
    with open(r'sample.txt', 'w') as writer:
        for line in reversed(content):
            writer.write(line)

