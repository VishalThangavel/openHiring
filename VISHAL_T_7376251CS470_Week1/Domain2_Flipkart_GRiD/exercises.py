# Day 4: five conditional and loop exercises

# 1. Even or odd
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# 2. Largest of three numbers
a, b, c = 12, 45, 30
if a >= b and a >= c:
    print("Largest:", a)
elif b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

# 3. Multiplication table
for i in range(1, 11):
    print(number, "x", i, "=", number * i)

# 4. Sum of digits
remaining = abs(number)
total = 0
while remaining > 0:
    total += remaining % 10
    remaining //= 10
print("Sum of digits:", total)

# 5. Prime check
is_prime = number > 1
for divisor in range(2, int(number ** 0.5) + 1 if number > 1 else 2):
    if number % divisor == 0:
        is_prime = False
        break
print("Prime" if is_prime else "Not prime")
