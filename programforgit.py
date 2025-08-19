def prime(n):
    if n < 2:
        return "Composite"
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return "Composite"
    return "Prime"

try:
    n = int(input("Enter a number: "))
    print(prime(n))
except ValueError:
    print("Invalid input. Please enter an integer.")

