"""
Week 2: Data Structures and Functions
"""

# Sum of squares using list comprehension
def sum_of_squares(numbers):
    return sum([n**2 for n in numbers])

# Filter even numbers
def filter_even(numbers):
    return list(filter(lambda x: x % 2 == 0, numbers))

# Data cleaning - remove duplicates
def remove_duplicates(data):
    return list(set(data))

if __name__ == "__main__":
    nums = [1, 2, 2, 3, 4, 4, 5]
    print("Sum of squares:", sum_of_squares(nums))
    print("Even numbers:", filter_even(nums))
    print("Without duplicates:", remove_duplicates(nums))
