import math


def trace(func):
    def wrapper(*args, **kargs):
        res = func(*args, **kargs)
        print(func.__name__, func.__module__, args, kargs, res)
        return res
    
    return wrapper


@trace
def f(f1):
    return f1(3)


@trace
def sin_b(x):
    return math.sin(x)


def h(f1):

    def my_f(st):
        print(st)
        return 1

    return my_f






def test():
    print(f(sin_b))
    print(h(sin_b)("output"))
    
    print(sin_b(2))
    