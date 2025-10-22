from time import time
def timing(fn):
    def wrapper(*a, **k):
        start_time: float = time()
        res = fn(*a, **k)
        runTime: float = time() - start_time
        print(f"function {fn.__name__} took {runTime:.5f}s")
        return res
    return wrapper
@timing
def calculation(rangeLength):
   
    return sum(range(rangeLength))

print (calculation(10000000))