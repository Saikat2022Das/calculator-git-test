def do_add(a: int, b: int) -> int:
    return a + b

def do_subtract(a: int, b: int) -> int:
    return a - b

def do_division(a: int, b: int) -> float:
    try:
        return a/b
    except ZeroDivisionError as e:
        print("Error: Division by zero is not allowed.")
        raise e

if __name__ == "__main__":
    print("Calculator functions are ready to use.")