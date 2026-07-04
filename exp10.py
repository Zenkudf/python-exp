def convert_km_to_miles():
    # Define the standard conversion factor
    CONVERSION_FACTOR = 0.621371
    
    try:
        # Request numeric input from the user
        kilometers = float(input("Enter distance in kilometers: "))
        
        # Calculate the equivalent distance in miles
        miles = kilometers * CONVERSION_FACTOR
        
        # Display the result formatted to 2 decimal places
        print(f"\n{kilometers:.2f} kilometers is equal to {miles:.2f} miles.")
        
    except ValueError:
        print("\nInvalid input! Please enter a valid numerical value.")

# Run the program
if __name__ == "__main__":
    convert_km_to_miles()

