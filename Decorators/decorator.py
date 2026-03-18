from time import time


def my_decorator(func):
    def wrap_func(*args, **kwargs):
        print("******")
        func(*args, **kwargs)
        print("******")
    return wrap_func

# normal way of using a decorator
# @my_decorator
# def hello():
#     print("Hello")


# @my_decorator
# def bye():
#     print("Bye")

# functions with arguments

@my_decorator
def hello(name: str):
    print(f"Hello, {name}!")


# hello(name="Alice")


# Own decorator


def performance(func):
    def wrapper(*args, **kwargs):
        start = time()
        result = func(*args, **kwargs)
        end = time()
        print(f"Time taken: {end - start} seconds")
        return result
    return wrapper


@performance
def long_time():
    for i in range(1):
        i*5


long_time()
