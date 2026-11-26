import random

# Store tasks in a list that updates while the program runs
tasks = []


# Tool 1: Manages a dynamic to-do list where users can add, view, and remove tasks
def todo_list_tool():
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Remove a task")
        print("4. Back to main menu")
        action = input("Select an action (1-4): ").strip()

        if action == "1":
            if len(tasks) == 0:
                print("Your to-do list is currently empty.")
            else:
                print("\nYour Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
        elif action == "2":
            new_task = input("Enter a new task: ").strip()
            if new_task:
                tasks.append(new_task)
                print(f"Added '{new_task}' to your list!")
            else:
                print("Task cannot be empty.")
        elif action == "3":
            if len(tasks) == 0:
                print("Nothing to remove — your list is empty.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
                choice = input("Enter the task number to remove: ").strip()
                if choice.isdigit() and 1 <= int(choice) <= len(tasks):
                    removed = tasks.pop(int(choice) - 1)
                    print(f"Removed '{removed}' from your list.")
                else:
                    print("Invalid task number. Please try again.")
        elif action == "4":
            print("Returning to the main menu...")
            break
        else:
            print(f"'{action}' is not a valid option. Please enter 1, 2, 3, or 4.")


# Tool 2: Performs basic arithmetic (+, -, *, /) on two user-entered numbers
def calculator_tool():
    print("\n--- Simple Calculator ---")
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Choose an operation (+, -, *, /): ").strip()
        num2 = float(input("Enter the second number: "))

        if operator == "+":
            result = num1 + num2
            print(f"Result: {num1} + {num2} = {result}")
        elif operator == "-":
            result = num1 - num2
            print(f"Result: {num1} - {num2} = {result}")
        elif operator == "*":
            result = num1 * num2
            print(f"Result: {num1} * {num2} = {result}")
        elif operator == "/":
            if num2 == 0:
                print("Error: Cannot divide by zero.")
            else:
                result = num1 / num2
                print(f"Result: {num1} / {num2} = {result}")
        else:
            print(f"Unsupported operator '{operator}'. Please use +, -, *, or /.")
    except ValueError:
        print("Invalid input: Please enter valid numeric values.")


# Tool 3: Runs an interactive guessing game for a secret number between 1 and 20
def guessing_game_tool():
    print("\n--- Number Guessing Game ---")
    secret = random.randint(1, 20)
    attempts = 0
    print("I am thinking of a number between 1 and 20.")

    while True:
        guess_text = input("Take a guess: ").strip()
        if not guess_text.isdigit():
            print("Please enter a whole number between 1 and 20.")
            continue

        guess = int(guess_text)
        attempts += 1

        if guess < 1 or guess > 20:
            print("Stay within range! Pick a number between 1 and 20.")
        elif guess < secret:
            print(f"{guess} is too low. Try again!")
        elif guess > secret:
            print(f"{guess} is too high. Try again!")
        else:
            print(f"Spot on! You guessed {secret} in {attempts} attempt(s)!")
            break


# Main program loop
print("Welcome to your Personal Mini-Toolkit! Let's get things done.")

while True:
    print("\n=== Personal Mini-Toolkit ===")
    print("1. To-Do List Manager")
    print("2. Simple Calculator")
    print("3. Number Guessing Game")
    print("4. Quit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        todo_list_tool()
    elif choice == "2":
        calculator_tool()
    elif choice == "3":
        guessing_game_tool()
    elif choice == "4":
        print("Thanks for using the Personal Mini-Toolkit. Goodbye!")
        break
    else:
        print(f"Sorry, '{choice}' is not on the menu. Please choose 1, 2, 3, or 4.")