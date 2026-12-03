# Q42: Demonstrate the use of the id() function for different variables.

a = 100
b = 200
c = a

print("id(a):", id(a))
print("id(b):", id(b))
print("id(c):", id(c))
print("a and c share the same id:", id(a) == id(c))
print("a and b share the same id:", id(a) == id(b))

