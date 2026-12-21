import random


def countdown(n):
    while n >= 1:
        yield n
        n -= 1


for number in countdown(random.randint(1, 100)):
    print(number)