original = "Python Programming"
reversed_str = ""
index = len(original) - 1
while index >= 0:
    reversed_str += original[index]
    index -= 1
print("Original String:", original)
print("Reversed String:", reversed_str)
