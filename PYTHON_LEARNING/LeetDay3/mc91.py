def mc91(n):
    if n<=100:
        return 91
    return n-10
print(mc91(90))
print(mc91(111))

# Using recursion
print("Using recursuion:")
def mc91(n):
    if n>100:
        return n-10
    return mc91(mc91(n+11))
print(mc91(90))
print(mc91(111))