"""CodSoft Task 1: Command-line To-Do List (tasks are saved in tasks.json)."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")

def load_tasks():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read saved tasks. Starting with an empty list.")
    return []

def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=4), encoding="utf-8")

def show_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return
    print("\n--- TO-DO LIST ---")
    for number, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"{number}. [{status}] {task['title']}")

def main():
    tasks = load_tasks()
    while True:
        print("\n===== TO-DO LIST =====")
        print("1. View tasks\n2. Add task\n3. Mark task complete")
        print("4. Delete task\n5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Enter the task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task added.")
            else:
                print("Task cannot be empty.")
        elif choice == "3":
            show_tasks(tasks)
            try:
                number = int(input("Task number to mark complete: "))
                if 1 <= number <= len(tasks):
                    tasks[number - 1]["done"] = True
                    save_tasks(tasks)
                    print("Task marked complete.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            show_tasks(tasks)
            try:
                number = int(input("Task number to delete: "))
                if 1 <= number <= len(tasks):
                    removed = tasks.pop(number - 1)
                    save_tasks(tasks)
                    print(f"Deleted: {removed['title']}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose an option from 1 to 5.")

if __name__ == "__main__":
    main()
