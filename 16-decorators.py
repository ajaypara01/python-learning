def debug(func):
    ### A decorators that print the function name and it's arguments before calling the function ###
    def wrapper(*args, **kwargs):

        args_str = ", ".join( str(arg) for arg in args)
        kwargs_str = ", ".join(f"{key}={value}" for key, value in kwargs.items())
        print(f"Calling {func.__name__} with arguments: {args_str}, {kwargs_str}")
        return func(*args, **kwargs)
    return wrapper


@debug
def hello(name):
    return f"Hello, {name}!"

@debug
def add(a, b):
    return a + b
@debug
def log_message(message, level="INFO"):
    return f"[{level}] {message}"

hello_result = hello("Alice")
add_result = add(5, 3)
log_result = log_message("This is a debug message", level="DEBUG")



