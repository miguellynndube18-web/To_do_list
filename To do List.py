tasks = ["cook", "eat", "bath"]

while True:
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Exit")

    Action= input("Select: ")

    if Action == "1":
        Task = input("Enter task: ")
        tasks.append(Task)
        
    elif Action == "2":
        print("Tasks:") 
        for Task in tasks:
            print("-", Task)

    elif Action== "3":
        break
    else:
        print("Invalid Action")