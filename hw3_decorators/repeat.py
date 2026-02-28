

def repeat(n_times):
    def decorator(f):
        def wrapper(*args, **kargs):
            for _ in range(n_times):
                res = f(*args, **kargs)

        return wrapper
    return decorator

@repeat(3)
def hi():
    print('hello')