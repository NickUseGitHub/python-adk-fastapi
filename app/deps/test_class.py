class TestClass:
  def __init__(self):
    print("call init once")
    self.__test_number = 5

  def get_number(self):
    return self.__test_number