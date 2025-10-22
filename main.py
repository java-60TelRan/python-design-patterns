def any_function(*a, **k):
    print(a)
    print(k)
    
any_function()
any_function(op='*')
any_function(1, 2,3, op='*')
