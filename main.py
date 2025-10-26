a:int =100000
b:int = 100000
c: int = 100001
print (a is b)
print(f"address of a is {id(a)}; address of b is {id(b)}")
a = a + 1
print(f"address of a is {id(a)}; address of b is {id(b)}")
print (a is c) #False - FlyWeight pattern is applied only for constants
a = 100001
print (a is c) #True as a be assigned with constant

