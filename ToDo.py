from pathlib import Path

tasks_file = Path(__file__).with_name("tasks.txt")

while True:
    print("\n1. Add a task")
    print("2. View tasks")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter a task: ")
        with tasks_file.open("a", encoding="utf-8") as file:
            file.write(task + "\n")
        print("Task saved!")

    elif choice == "2":
        if tasks_file.exists():
            print(tasks_file.read_text(encoding="utf-8"))
        else:
            print("No tasks yet.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")