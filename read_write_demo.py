file = open('sample.txt')
#Read all the contents of file
#print(file.read()) # read all
#print(file.read(10)) # read 10 characters
#print(file.readline()) # read one single line at a time readline()
#print(file.readline())


#Print line by line using readLine method
#line = file.readline()
#while line!='':
#    print(line)
#    line = file.readline()
# lines = file.readlines()
# print(lines)
# print(len(lines))
# print(len(lines[2]))

for line in file.readlines():
    print(line)
    print(len(line))
    print(len(line[2]))



file.close()