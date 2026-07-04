# Take integer input from the user
try:
    num = int(input("Enter a number: "))

    # Check if the remainder is 0 when divided by 2
    if num % 2 == 0:
        print(f"{num} is an Even number.")
    else:
        print(f"{num} is an Odd number.")

except ValueError:
    print("Invalid input! Please enter a valid integer.")
