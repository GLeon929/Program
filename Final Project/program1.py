tasks = []
if open("todo,txt", "a+").tell() > 0:
    with open("todo.txt", "r") as f:
        tasks = [line.strip() for line in f]
while True:
    cmd = input("\n1:Add, 2:Remove, 3:Show, 4:Sort, 5:Save & Quit: ")
    if cmd == "1":
        tasks.append(input("Task:"))
    elif cmd == "2":
        tasks.pop(int(input("Index:")))
    elif cmd == "3":
        print(tasks)
    elif cmd == "4":
        tasks.sort()
    elif cmd == "5":
        with open("todo.txt", "w") as f:
            for task in tasks:
                f.write(task + "\n")
        break