# 1. 
def check_sign(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

# 2. 
    def check_even_odd(num):
    return "Even" if num % 2 == 0 else "Odd"

# 3.
def get_greater(a, b):
    return a if a > b else b

# 4.
def is_eligible_to_vote(age):
    return age >= 18

# 5.
def is_divisible_by_5(num):
    return num % 5 == 0

# 6.
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# 7.
    def check_vowel_consonant(char):
    if char.lower() in 'aeiou':
        return "Vowel"
    elif char.isalpha():
        return "Consonant"
    return "Not a letter"

#8.
  def find_largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
# 9. 
def sum_1_to_100():
    total = 0
    for i in range(1, 101):
        total += i
    return total

# 10. 
def print_multiplication_table(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

# 11. 
def calculate_square(num):
    return num ** 2

# 12.
def calculate_factorial(num):
    if num < 0:
        return "Undefined for negative numbers"
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

# 13.
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# 14.
def sum_of_digits(num):
    return sum(int(digit) for digit in str(abs(num)))

# 15.
def sum_up_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total 



# 1.
print("All elements:")
for num in numbers:
    print(num, end=" ")
print()

# 2.
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print(f"Largest element: {largest}")

# 3.
smallest = numbers[0]
for num in numbers:
    if num < smallest:
        smallest = num
print(f"Smallest element: {smallest}")

# 4. 
total_sum = 0
for num in numbers:
    total_sum += num
print(f"Sum of elements: {total_sum}")

# 5. 
average = total_sum / len(numbers)
print(f"Average of elements: {average}")

# 6. 
even_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
print(f"Count of even numbers: {even_count}")

# 7.
odd_numbers = []
for num in numbers:
    if num % 2 != 0:
        odd_numbers.append(num)
print(f"New list with odd numbers: {odd_numbers}")

# 8.
target = 23
found = False
for num in numbers:
    if num == target:
        found = True
        break
print(f"Does {target} exist? {found}")

# 9. 
reversed_list = []
for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])
print(f"Reversed list: {reversed_list}")

# 10. 
first_max = second_max = float('-inf')
for num in numbers:
    if num > first_max:
        second_max = first_max
        first_max = num
    elif num > second_max and num != first_max:
        second_max = num
print(f"Second largest element: {second_max}")


# 1. 
student = {
    "name": "Alex",
    "age": 21,
    "city": "New York"
}
print("Initial dictionary:", student)

# 2. 
print("Keys:")
for key in student.keys():
    print(key)

# 3. 
print("Values:")
for value in student.values():
    print(value)

# 4. 
student["grade"] = "A"
print("After adding pair:", student)

# 5. 
student["city"] = "Los Angeles"
print("After updating city:", student)

# 6. 
key_to_check = "age"
exists = key_to_check in student
print(f"Does key '{key_to_check}' exist?: {exists}")

# 7. 
removed_value = student.pop("grade", None)
print("After removing key:", student)

# 8. 
pair_count = len(student)
print(f"Total number of pairs: {pair_count}")

# 9. 
print("Iterating through dictionary:")
for key, value in student.items():
    print(f"{key}: {value}")

# 10. 
classroom = {
    "Emma": 85,
    "Liam": 92,
    "Sophia": 78,
    "Noah": 95,
    "Olivia": 91
}
highest_student = None
highest_mark = -1

for name, mark in classroom.items():
    if mark > highest_mark:
        highest_mark = mark
        highest_student = name

print(f"Top student: {highest_student} with {highest_mark} marks.")
