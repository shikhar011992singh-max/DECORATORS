from functools import wraps
def my_decorator(func): #this func can be rename to nything
    @wraps(func)
    def wrapper():
      print("before function runs")
      func()
      print("after function runs")
    return wrapper

@my_decorator
def greet():
      print("hello from chaicode")

greet()
print(greet.__name__)