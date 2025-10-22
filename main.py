def multiply(*numbers) -> int:
    res:int = 1
    print(numbers)
    for num in numbers:
        res *= num
    return res    

print (multiply(3,4, 5,7))

