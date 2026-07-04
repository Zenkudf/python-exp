# Python program to check leap year using conditional expressions

# Prompt the user to type a year
year = int(input("Enter a year: "))

# A leap year is divisible by 4 and (not divisible by 100 OR divisible by 400)
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
