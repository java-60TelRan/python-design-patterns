a = (3, 4)
b = (3, 4)
print (a is b) # True
c = [3, 4]
d = [3, 4]
print (c is d) #False as isn't same
print (c == d) #True as is equal
c.append(5)
print (c == d) #False
