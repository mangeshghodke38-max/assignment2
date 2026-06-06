# 1. Check whether a number is positive, negative, or zero
def check_sign(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

# 2. Check whether a number is even or odd
def check_even_odd(num):
    return "Even" if num % 2 == 0 else "Odd"

# 3. Return the greater of two numbers
def get_greater(a, b):
    return a if a > b else b

# 4. Check whether a person is eligible to vote (age >= 18)
def is_eligible_to_vote(age):
    return age >= 18

# 5. Check whether a number is divisible by 5
def is_divisible_by_5(num):
    return num % 5 == 0

# 6. Check whether a given year is a leap year or not
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# 7. Check whether a character is a vowel or a consonant
def check_vowel_consonant(char):
    if char.lower() in 'aeiou':
        return "Vowel"
    elif char.isalpha():
        return "Consonant"
    return "Not a letter"

# 8. Find the largest among three numbers
def find_largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# 9. Calculate the sum of numbers from 1 to 100
def sum_1_to_100():
    total = 0
    for i in range(1, 101):
        total += i
    return total

# 10. Print the multiplication table of a given number
def print_multiplication_table(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

# 11. Calculate and return the square of a number
def calculate_square(num):
    return num ** 2

# 12. Calculate the factorial of a number using a loop
def calculate_factorial(num):
    if num < 0:
        return "Undefined for negative numbers"
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

# 13. Check whether a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# 14. Calculate the sum of digits of a number
def sum_of_digits(num):
    return sum(int(digit) for digit in str(abs(num)))

# 15. Accepts a number n and returns the sum of all numbers from 1 to n
def sum_up_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total