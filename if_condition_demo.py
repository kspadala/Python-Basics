greeting = "Good Morning"
if greeting == "Morning":
    print("Condition Matches")
    print("second line")
elif greeting == "Good Morning":
    print("Condition Matches")
    print("else if condition match line")
else:
    print("Condition Not Matches")
    print("else block")
print("out of if condition")


print(greeting)
print(type(greeting))