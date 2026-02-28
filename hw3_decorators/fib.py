
from functools import wraps

def cache(func):
    _cache = {}

    @wraps(func)
    def wrapper(*args):
        if args in _cache:
            return _cache[args]
        else:
            res = func(*args)
            _cache[args] = res
            return res
        
    return wrapper


@cache
def fib(n):
    if n in (0, 1):
        return n
    return fib(n - 1) + fib(n - 2)

