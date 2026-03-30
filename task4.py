def factorial(n):
    if n < 0:
        return "Error: Negative numbers not allowed"
    elif n == 0:
        return 1
    else:
        return n * factorial(n - 1)

# Example
print("\nFactorial of 5:", factorial(5))
print("Factorial of -3:", factorial(-3))