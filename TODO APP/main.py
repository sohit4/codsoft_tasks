import json

# LOAD TASKS FROM FILE
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except:
        return []

# SAVE TASKS TO FILE
def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

# LOAD EXISTING TASKS
tasks = load_tasks()

while True:

    print("\nTO DO LIST")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    # ADD TASK
    if choice == "1":
        task_name = input("Enter task: ")

        new_task = {
            "title": task_name,
            "completed": False
        }

        tasks.append(new_task)
        save_tasks(tasks)

        print("Task added")

    # VIEW TASKS
    elif choice == "2":

        if len(tasks) == 0:
            print("No tasks")

        else:
            i = 0
            while i < len(tasks):

                if tasks[i]["completed"] == True:
                    print(i + 1, "[Done]", tasks[i]["title"])
                else:
                    print(i + 1, "[Not Done]", tasks[i]["title"])

                i = i + 1

    # COMPLETE TASK
    elif choice == "3":

        if len(tasks) == 0:
            print("No tasks")

        else:
            i = 0
            while i < len(tasks):
                print(i + 1, tasks[i]["title"])
                i = i + 1

            num = int(input("Enter task number: "))

            if num > 0 and num <= len(tasks):
                tasks[num - 1]["completed"] = True
                save_tasks(tasks)
                print("Task completed")
            else:
                print("Wrong number")

    # DELETE TASK
    elif choice == "4":

        if len(tasks) == 0:
            print("No tasks")

        else:
            i = 0
            while i < len(tasks):
                print(i + 1, tasks[i]["title"])
                i = i + 1

            num = int(input("Enter task number to delete: "))

            if num > 0 and num <= len(tasks):
                tasks.pop(num - 1)
                save_tasks(tasks)
                print("Task deleted")
            else:
                print("Wrong number")

    # EXIT
    elif choice == "5":
        print("Bye bye")
        break

    else:
        print("Invalid choice")