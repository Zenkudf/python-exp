import math

# Get number input from user and convert to float
num = float(input("Enter a positive number: "))

if num >= 0:
    # Calculate square root
    result = math.sqrt(num)
    print(f"The square root of {num} is {result}")
else:
    print("Real square roots cannot be found for negative numbers.")
