# Python program to find the factorial of a number using a loop

def find_factorial_iterative(num):
    # Factorial is not defined for negative numbers
    if num < 0:
        return "Factorial does not exist for negative numbers."
    # The factorial of 0 is 1
    elif num == 0:
        return 1
    else:
        factorial = 1
        # Loop from 1 to num (inclusive)
        for i in range(1, num + 1):
            factorial *= i
        return factorial

# Take input from the user
try:
    user_input = int(input("Enter an integer: "))
    result = find_factorial_iterative(user_input)
    print(f"The factorial of {user_input} is: {result}")
except ValueError:
    print("Invalid input. Please enter a valid integer.")

