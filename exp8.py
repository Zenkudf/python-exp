import math

def is_prime(n):
    # Numbers less than or equal to 1 are not prime
    if n <= 1:
        return False
        
    # 2 is the only even prime number
    if n == 2:
        return True
        
    # Exclude all other even numbers
    if n % 2 == 0:
        return False
        
    # Check odd factors from 3 up to the square root of n
    # The step of 2 skips even numbers entirely
    limit = int(math.sqrt(n)) + 1
    for i in range(3, limit, 2):
        if n % i == 0:
            return False
            
    return True

# Accept input from the user
try:
    user_num = int(input("Enter an integer to check: "))
    
    if is_prime(user_num):
        print(f"{user_num} is a prime number.")
    else:
        print(f"{user_num} is not a prime number.")
except ValueError:
    print("Please enter a valid integer.")

