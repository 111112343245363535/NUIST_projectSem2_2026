# Ex5.py - Calculate factorial using while and for loops
def factorial_while(n):
    """Calculate factorial using while loop"""
    if n < 0:
        return "Error: Negative numbers have no factorial!"
    result = 1
    i = 1
    while i <= n:
        result *= i
        i += 1
    return result

def factorial_for(n):
    """Calculate factorial using for loop"""
    if n < 0:
        return "Error: Negative numbers have no factorial!"
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

# Main program
if __name__ == "__main__":
    num_input = input("Enter a non-negative integer to calculate its factorial: ")
    num = int(num_input)
    print(f"\nFactorial of {num} using while loop: {factorial_while(num)}")
    print(f"Factorial of {num} using for loop: {factorial_for(num)}")

