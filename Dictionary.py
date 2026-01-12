task_list = {}
task_id = 1

def add_task():
    global task_id
    enter_task = input("Enter your task: ")
    task_list[task_id] = enter_task
    print("Task added")
    task_id += 1

def remove_task():
    try:
        remove_id = int(input("Enter task ID you want to remove: "))
        if remove_id in task_list:
            del task_list[remove_id]
            print("Task removed")
        else:
            print("Task not found")
    except ValueError:
        print("Please enter a valid number")

def show_task():
    print(task_list)

while True:
    print("1. Add task")
    print("2. Remove task")
    print("3. Show tasks")
    print("4. Exit")
    choice = int(input("Enter your choice (1-4): "))
    if choice == 1:
        add_task()
    elif choice == 2:
        remove_task()
    elif choice == 3:
        show_task()
    elif choice == 4:
        break
    else:
        print("Invalid choice")