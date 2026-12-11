from decorator import divide

@divide
def multiply(number1, number2):
    return(number1 * number2)


def show_result(result):
    print("результат після ділення на 2:", result)
    

def main():
    number1 = float(input("Введіть перше число:"))
    number2 = float(input("Введіть друге число:"))
    result = multiply(number1, number2)
    show_result(result)


if __name__ == "__main__":
    main()