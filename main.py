# Step 1: Input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Step 2: Swap using a temporary variable
temp = a
a = b
b = c
c = temp

# Step 3: Output
print("After swapping:")
print("a =", a)
print("b =", b)
print("c =", c)
