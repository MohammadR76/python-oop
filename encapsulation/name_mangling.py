class Test():
    def __init__(self):
        self.__private = "private"


obj = Test()

print(obj._Test__private)
# return Base:  _ClassName__attribute
