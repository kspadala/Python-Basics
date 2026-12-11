values = [1, 2, "test", 3.4, 6]
print(values[0])
print(values[2])
print(values[-1])
print(values[1:3])

values.insert(3, "hello")
print(values)
values.append("world")
print(values)
values[2] = "hello"
values[3] = "world"

print(values)
del values[-1]
print(values)


#tuple - same a list datatype but immutable

val = (1, 2, "hello", 3.4)
print(val[1])

print(val)

#Dictionary

dic = {"a": 2, 4: "test", "c": "Hello World"}
print(dic)
print(dic["a"])
print(dic[4])
print(dic["c"])

# Creating Dictionaries
dict = {}
dict["firstname"] = "Hello"
dict["lastname"] = "World"
dict["age"] = 4
print(dict)
print(dict["lastname"])