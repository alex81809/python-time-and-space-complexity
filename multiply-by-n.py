def multiply_one_iteration(a, b):
    return a * b

def multiply_n_iterations(a, b):
    result = 0
    for _ in range(abs(b)):
        result += a
    
    return result if b >= 0 else -result

# Testing the functions 
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(f"Result (1 iteration): {multiply_one_iteration(num1, num2)}")
print(f"Result ({num2} iterations): {multiply_n_iterations(num1, num2)}")
