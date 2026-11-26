Here is the complete solution for **Week 8 Assignment: Final Project — Personal Mini-Toolkit** on [PLP Academy](https://academy.powerlearnprojectafrica.org/dashboard), covering `toolkit_plan.txt`, `toolkit.py`, `README.md`, and the screenshot/GitHub submission checklist.

---

### 1. `toolkit_plan.txt`

Create `toolkit_plan.txt` with your project blueprint:

```text
PERSONAL MINI-TOOLKIT PLAN

1. Chosen Tools & Descriptions:
- Tool 1: To-Do List Manager — Allows the user to add, view, and remove tasks from a personal task list while the program runs.
- Tool 2: Simple Calculator — Takes two numbers and an operator (+, -, *, /) from the user and calculates the result safely.
- Tool 3: Number Guessing Game — Picks a secret number between 1 and 20 and lets the user guess until they find it, giving higher/lower hints.

2. Exact Menu Text:
=== Personal Mini-Toolkit ===
1. To-Do List Manager
2. Simple Calculator
3. Number Guessing Game
4. Quit
Choose an option (1-4): 

3. Concepts Used per Tool:
- Main Menu: while loop, if/elif/else conditionals, input/output, f-strings
- Tool 1 (To-Do List Manager): list (append/pop/enumerate), while loop, for loop, if/elif/else conditionals, f-strings
- Tool 2 (Simple Calculator): if/elif/else conditionals, float conversion, try/except error handling, f-strings
- Tool 3 (Number Guessing Game): random module, while loop, if/elif/else conditionals, counter variable, f-strings

```

---

### 2. `toolkit.py`

Create `toolkit.py` with comments above each tool, a welcoming start message, a resilient `while` menu loop, and all three tools using lists, loops, conditionals, and f-strings:

```python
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

```

---

### 3. `README.md`

Includes the project title, overview, instructions to run, and a 6-sentence reflection addressing the three required questions:

```markdown
# Final Project: Personal Mini-Toolkit

## What This Toolkit Does
The Personal Mini-Toolkit is a menu-driven Python command-line application that brings together variables, loops, conditionals, lists, and f-strings in one interactive program. From the main menu, users can manage a live to-do list (add, view, and remove tasks), run basic arithmetic calculations, or play a number-guessing game with higher/lower hints until they choose to quit.

## How to Run It
1. Make sure Python 3 is installed on your computer.
2. Open a terminal in the project folder (`plp-python-week8`).
3. Run the program with:
   ```bash
   python toolkit.py

```

4. Enter `1`, `2`, `3`, or `4` at the prompt to launch a tool or exit the program.

## Reflection

The hardest part of building this project was structuring the nested loops cleanly so that sub-menus like the To-Do List Manager returned smoothly to the main menu without exiting the entire program. The bug that took the longest to fix was handling non-numeric input when removing a task or guessing a number, because calling `int()` directly on letters caused a `ValueError` crash until I added `.isdigit()` checks and `try`/`except` blocks. Testing invalid menu entries also reminded me how important `.strip()` is when users accidentally type extra spaces. If I had one more week, I would upgrade the To-Do List Manager to save and load tasks from a `.txt` or `.csv` file so tasks persist after closing the program. I would also add a countdown timer and a unit converter to expand the toolkit even further.

```

---

### 4. Screenshots & GitHub Submission Checklist

1. Create a folder named `screenshots/` inside your project directory and capture 4 screenshots while running `python toolkit.py`:
   - `screenshots/invalid_choice.png`: Main menu rejecting an invalid option (e.g., entering `9` or `abc`) and looping back cleanly.
   - `screenshots/todo_list.png`: Adding, viewing, and removing a task in Tool 1.
   - `screenshots/calculator.png`: Running a calculation in Tool 2.
   - `screenshots/guessing_game.png`: Playing and winning a round in Tool 3.
2. Create a **public** GitHub repository named `plp-python-week8`.
3. Push `toolkit_plan.txt`, `toolkit.py`, `README.md`, and the `screenshots/` folder to the repository.
4. Open `[https://github.com/](https://github.com/)<your-username>/plp-python-week8` in an incognito/private browser window to verify all files and screenshots are publicly visible, then submit that link on [PLP Academy](https://academy.powerlearnprojectafrica.org/dashboard).

<FollowUp label="Want me to provide the exact Git commands to push this project?" query="Give me the exact Git commands to initialize my folder, commit toolkit_plan.txt, toolkit.py, README.md, and screenshots/, and push to GitHub repository plp-python-week8."/>

```