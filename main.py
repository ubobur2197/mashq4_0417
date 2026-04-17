# 1
result = list(map(lambda x: x**3, [1, 2, 3, 4]))
print(result)


# 2
nums = [2, 3, 4, 5, 6, 7, 8]
primes = list(filter(lambda x: x > 1 and all(x % i != 0 for i in range(2, int(x**0.5)+1)), nums))
print(primes)


# 3
def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

g = fib()
print([next(g) for _ in range(10)])


# 4
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()
        print(end - start)
        return res
    return wrapper

@timer
def test():
    for _ in range(1000000):
        pass

test()


# 5
data = [
    {"name": "Ali", "score": 80},
    {"name": "Vali", "score": 95},
    {"name": "Hasan", "score": 70}
]
print(max(data, key=lambda x: x["score"]))
