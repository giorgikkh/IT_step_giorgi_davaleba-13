import random

def fibonacci(n):
    previous, current = 0, 1
    for _ in range(n):
        yield previous
        previous, current = current, previous + current


for number in fibonacci(random.randint(1, 50)):
    print(number)