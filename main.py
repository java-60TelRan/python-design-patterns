from time import time
def timing(nRuns = 1):
    def timing_dec(fn):
        def wrapper(*a, **k):
            start_time: float = time()
            res = fn(*a, **k)
            for i in range(nRuns - 1):
               fn(*a, **k) 
            runTime: float = time() - start_time
            print(f"function {fn.__name__} took {runTime:.5f}s")
            return res
        return wrapper
    return timing_dec
@timing(10)
def calculation(rangeLength):
   
    return sum(range(rangeLength))

print (calculation(10000000))