from utils import square, is_even, celsius_to_fahrenheit, greet

def main():
    name = input("Enter your name: ")
    print(greet(name))

    user_input = float(input("Enter a number: "))
    
    # Calculate results
    sq_result = square(user_input)
    even_result = is_even(user_input)
    fah_result = celsius_to_fahrenheit(user_input)
    
    # Print results
    print(f"Square: {sq_result}")
    print(f"Even: {even_result}")
    print(f"Fahrenheit equivalent: {fah_result}°F")

if __name__ == "__main__":
    main()