"""
Task 2: List Management with Error Handling
1. Write a Python script (e.g., list_manager.py) that manages a list of integers
using a text-based menu. The menu should offer the following options:
   (a) Add a number: Prompt the user for an integer and append it to the list.
   (b) Remove a number: Prompt for an index and attempt to remove the element at that index using list.pop(index).
   (c) Display the list: Print the current list of numbers.
   (d) Quit: Exit the program.
2. Use a loop to continuously display the menu until the user chooses to quit.
3. Implement error handling using try/except:
   - Catch errors when a non-integer is entered for the number or index.
   - Catch an IndexError if the user provides an invalid index for removal.
4. Display clear error messages for any exceptions without terminating the program abruptly.
"""

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Add a Number: Prompt the user for an integer and append it to the list.
def add_number(numbers):
    try:
        number = int(input("\nEnter a number to add: "))
        numbers.append(number)
        print(f"\n{number} added successfully!")
    except ValueError:
        print("\nInvalid input. Please enter an integer.")

    input("\nPress Enter to continue...")

# Display the List: Print the current list of numbers.
def display_list(numbers):
    if not numbers:
        print("\nNumber list is empty.")
    else:
        print("\nNumbers: ", end="")
        for number in numbers:
            print(number, end=" ")
        print()

    input("\nPress Enter to continue...")

# Remove a Number: Prompt for an index and attempt to remove the element at that index.
def remove_number(numbers):
    try:
        index = int(input("\nEnter the index of the number to remove: "))
        removed_number = numbers.pop(index)
        print(f"\nNumber at index {index} ({removed_number}) removed successfully!")
    except (ValueError, IndexError):
        print("\nInvalid index. Please enter a valid index.")

    input("\nPress Enter to continue...")

# Exit: Exit the program.
def exit_program():
    exit()

# Display the menu after each action (except exit).
def print_menu():
    print("\n~oO----- List Manager Menu -----Oo~:")
    print("1. Add Number")
    print("2. Remove Number")
    print("3. Display List")
    print("4. Exit")


# Main application
def main():
    clear_screen()

    numbers = []
    choice = None

    while True:
        try:
            # clear_screen()

            print_menu()
            choice = input("\nEnter your choice (1-4): ")
            if choice == '1':
                add_number(numbers)
            elif choice == '2':
                remove_number(numbers)
            elif choice == '3':
                display_list(numbers)
            elif choice == '4':
                exit_program()
            else:
                print("\nInvalid choice. Please enter a number between 1 and 4.")
                input("\nPress Enter to continue...")
        except KeyboardInterrupt:
            print("\n\nPlease use the menu option to exit the program. Press Enter to continue...")
            input()

main()
