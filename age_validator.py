"""
Task 3: Custom Exception Test (Age Validator)
1. Write a function validate_age(age) that:
   - Accepts a parameter age.
   - Raises a ValueError with an appropriate message if the age is not between 0 and 120 (inclusive).
2. Write a short script (e.g., age_validator.py) that:
   - Prompts the user to enter their age.
   - Calls validate_age with the input value.
   - Uses try/except to catch the exception if the age is invalid, printing the error message.
   - If no exception is raised, prints a message indicating that the age is accepted.
"""

def validate_age(age):
    if not (0 <= age <= 120):
        raise ValueError("Age must be between 0 and 120.")

def main():
    try:
        valid = False
        while not valid:
            try:
                age_input = input("Enter your age: ")
                age = int(age_input)
                valid = True
            except ValueError:
                print("Invalid input. Please enter a valid integer for age.")

        validate_age(age)
        print("Age is accepted.")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()