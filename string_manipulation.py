"""
Task 1: String Manipulation Challenge
1. Write a Python script (e.g., string_manipulation.py) that:
   - Prompts the user to enter a sentence.
   - Converts the entire sentence to uppercase and prints the result.
   - Prints the sentence in reverse order.
   - Counts and displays the number of vowels (a, e, i, o, u, regardless of case) present
   in the sentence.
   - Replaces every space in the sentence with a hyphen (-) and prints the modified string.
2. Ensure that each output is clearly labeled (for example, “Uppercase:”, “Reversed:”, etc.).
"""
sentence = input("Please enter a sentence: ")

# Convert to uppercase
print("Uppercase:", sentence.upper())

# Print in reverse order
print("Reversed:", sentence[::-1])

# Count vowels
vowels = "aeiou"
vowel_count = sum(1 for char in sentence if char.lower() in vowels)
print("Number of vowels:", vowel_count)

# Replace spaces with hyphens
print("Modified string:", sentence.replace(" ", "-"))