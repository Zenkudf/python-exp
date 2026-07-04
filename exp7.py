# User inputs three numbers
n1 = float(input("Enter num1: "))
n2 = float(input("Enter num2: "))
n3 = float(input("Enter num3: "))

# Logic to find largest
if (n1 >= n2) and (n1 >= n3):
    print(f"Largest: {n1}")
elif (n2 >= n1) and (n2 >= n3):
    print(f"Largest: {n2}")
else:
    print(f"Largest: {n3}")
