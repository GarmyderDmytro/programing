def divide(func):
    def wrapper(number1, number2):
        result = func(number1, number2)
        return result / 2
    return wrapper