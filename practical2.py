#1. TEMPERATURE CONVERSION
def celsius_to_fahrenheit(c):
    f = (c * 9/5) + 32
    return f

c = float(input("Enter Celsius: "))
result = celsius_to_fahrenheit(c)

print("Fahrenheit:", result)

# 2.LARGEST OF THREE NUMBERS
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = int(input("Enter third number: "))

print("Largest number:", largest(x, y, z))

# 3.SIMPLE INTEREST CALCULATOR
def simple_interest(p, r=5, t=2):
    si = (p * r * t) / 100
    return si

p = float(input("Enter principal amount: "))

print("Simple Interest:", simple_interest(p))

# 4.MENU-DRIVEN CALCULATOR USING FUNCTIONS
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b != 0:
        return a / b
    else:
        return "Division not possible"

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == 1:
    print("Result:", add(a, b))
elif choice == 2:
    print("Result:", sub(a, b))
elif choice == 3:
    print("Result:", mul(a, b))
elif choice == 4:
    print("Result:", div(a, b))
else:
    print("Invalid choice")