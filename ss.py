# Pseudocode for a simple algorithm

# Function: Calculate the sum of numbers in a list
# Input: A list of numbers
# Output: The sum of all numbers

def calculate_sum(numbers):
    # Initialize sum to 0
    total = 0
    
    # Loop through each number in the list
    for num in numbers:
        # Add the current number to total
        total = total + num
    
    # Return the final sum
    return total


# Function: Find the maximum number in a list
# Input: A list of numbers
# Output: The largest number

def find_max(numbers):
    # Set max to the first number
    max_num = numbers[0]
    
    # Loop through remaining numbers
    for num in numbers[1:]:
        # If current number is greater than max, update max
        if num > max_num:
            max_num = num
    
    # Return the maximum number
    return max_num