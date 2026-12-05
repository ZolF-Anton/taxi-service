def decorator(function):
    def wrapper(*args, **kwargs):
        print("--------------------")
        result = function(*args, **kwargs)
        print("--------------------")
        return result

    return wrapper


@decorator
def say_hello():
    # print("--------------------")
    print("Hello!")
    # print("--------------------")


say_hello()
# decorated_say_hello = decorator(say_hello)
# decorated_say_hello()
