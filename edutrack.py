import csv
from datetime import date

FILE_NAME = "study_tasks.csv"


def load_tasks():
    """Read saved tasks from the CSV file."""
    tasks = []

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["completed"] = row["completed"] == "True"
                tasks.append(row)
    except FileNotFoundError:
        pass

    return tasks


def save_tasks(tasks):
    """Save all tasks to the CSV file."""
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["subject", "task", "deadline", "completed"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tasks)


def add_task(tasks):
    subject = input("Subject / course: ").strip()
    task_name = input("Task: ").strip()
    deadline = input("Deadline (YYYY-MM-DD): ").strip()

    if subject == "" or task_name == "" or deadline == "":
        print("Please fill in all fields.")
        return

    try:
        date.fromisoformat(deadline)
    except ValueError:
        print("Please enter the date in YYYY-MM-DD format.")
        return

    new_task = {
        "subject": subject,
        "task": task_name,
        "deadline": deadline,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    if len(tasks) == 0:
        print("You have no study tasks yet.")
        return

    print("\n--- MY STUDY TASKS ---")
    for number, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "Completed"
        else:
            status = "Not completed"

        print(str(number) + ". " + task["subject"] + " - " + task["task"])
        print("   Deadline: " + task["deadline"])
        print("   Status: " + status)


def complete_task(tasks):
    view_tasks(tasks)

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter the task number to mark complete: "))
        if number < 1 or number > len(tasks):
            print("That task number does not exist.")
            return

        tasks[number - 1]["completed"] = True
        save_tasks(tasks)
        print("Task marked as completed!")
    except ValueError:
        print("Please enter a number.")


def delete_task(tasks):
    view_tasks(tasks)

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter the task number to delete: "))
        if number < 1 or number > len(tasks):
            print("That task number does not exist.")
            return

        removed_task = tasks.pop(number - 1)
        save_tasks(tasks)
        print("Deleted: " + removed_task["task"])
    except ValueError:
        print("Please enter a number.")


def show_progress(tasks):
    total = len(tasks)
    completed = 0

    for task in tasks:
        if task["completed"]:
            completed += 1

    remaining = total - completed

    if total == 0:
        percentage = 0
    else:
        percentage = round(completed / total * 100)

    print("\n--- STUDY PROGRESS ---")
    print("Total tasks:", total)
    print("Completed:", completed)
    print("Remaining:", remaining)
    print("Progress:", str(percentage) + "%")


def main():
    tasks = load_tasks()

    while True:
        print("\n========== EDUTRACK ==========")
        print("1. Add a study task")
        print("2. View my tasks")
        print("3. Mark a task as complete")
        print("4. Delete a task")
        print("5. View study progress")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            show_progress(tasks)
        elif choice == "6":
            print("Good luck with your studies. Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
