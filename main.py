a: str = "123"
b: str = "123"
print(a is b)
c: int = 123
d: str = "1234"

print(a is str(c))
print ((a + "4") is d)
