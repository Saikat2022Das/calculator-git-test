from calc_func import do_add, do_subtract
from multiplication import do_multiply
from area import calculate_area_rectangle

def main():

    print("Welcome to the Calculator App")
    print("Select the function of given option\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Area of Rectangle")

    choice = input("Choice function: ")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if choice == "1":
        result = do_add(a, b)
        print(f"The result of addition is: {result}")
    elif choice == "2":
        result = do_subtract(a, b)
        print(f"The result of subtraction is: {result}")
    elif choice == "3":
        result = do_multiply(a, b)
        print(f"The result of multiplication is: {result}")
    elif choice == "4":
        result = calculate_area_rectangle(a, b)
        print(f"The area of the rectangle is: {result}")
    else:
        print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
