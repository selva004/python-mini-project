from time import sleep
task = []
ID = 0


def add():
    global ID

    titles = input("Enter task title: ")
    Description = input("Enter task description: ")

    ID += 1

    dic = {
        "TITLE": titles,
        "DESCRIPTION": Description,
        "ID": ID,
        "STATUS": "PENDING"
    }

    task.append(dic)
    print("Task added successfully!")


def view():
    if not task:
        print("Task list is empty!")
    else:
        print(f"{'ID':<10}{'TITLE':<18}{'DESCRIPTION':<46}{'STATUS':<10}")
        print("-" * 85)

    for i in task:
        print(f"{i['ID']:<10}{i['TITLE']:<18}{i['DESCRIPTION']:<46}{i['STATUS']:<10}")

def update():
    try:
        ID = int(input("Enter ID: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for i in task:
        if i["ID"] == ID:
            new_titles = input("Enter task new title: ")
            new_Description = input("Enter task new description: ")

            i["TITLE"] = new_titles
            i["DESCRIPTION"] = new_Description

            print("Task updated successfully!")
            break
    else:
        print("Task not found!")


def delete():
    try:
        ID = int(input("Enter ID: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for i in task:
        if i["ID"] == ID:
            task.remove(i)
            print("Task deleted successfully!")
            break
    else:
        print("Task not found!")


def Completed():
    try:
        ID = int(input("Enter ID: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for i in task:
        if i["ID"] == ID:
            i["STATUS"] = "COMPLETED"
            print("Task marked as completed!")
            break
    else:
        print("Task not found!")


def pending():
    count = 0
    print(f"{'ID':<10}{'TITLE':<25}{'DESCRIPTION':<46}{'STATUS':<15}")
    print("-" * 95)
    for i in task:
        if i["STATUS"] == "PENDING":

            print(f"{i['ID']:<10}{i['TITLE']:<25}{i['DESCRIPTION']:<46}{i['STATUS']:<15}")
            count += 1

    if count == 0:
        print("No pending tasks!")

def comp():
    count = 0
    print(f"{'ID':<10}{'TITLE':<25}{'DESCRIPTION':<46}{'STATUS':<15}")
    print("-" * 95)
    for i in task:
        if i["STATUS"] == "COMPLETED":

            print(f"{i['ID']:<10}{i['TITLE']:<25}{i['DESCRIPTION']:<46}{i['STATUS']:<15}")
            count += 1

    if count == 0:
        print("No completed tasks!")        


def main():

    to_do = ""

    while to_do not in ("8", "exit"):

        print("\nTO DO TASK")

        print("""
1 Add Task
2 View Task
3 Update Task
4 Delete Task
5 Mark Task as Completed
6 View Pending Task
7 View completed Task
8 Exit
""")

        to_do = input("Enter your choice: ").strip().lower()

        if to_do in ("1", "add task"):
            add()

        elif to_do in ("2", "view task"):
            view()

        elif to_do in ("3", "update task"):
            update()

        elif to_do in ("4", "delete task"):
            delete()

        elif to_do in ("5", "mark task as completed"):
            Completed()

        elif to_do in ("6", "view pending task"):
            pending()

        elif to_do in ("7", "view completed task"):
            comp()
            
        elif to_do in ("8", "exit"):
            sleep(0.1)

            print("Exiting TODO Application...")

        else:
            print("Invalid choice! Please select 1 to 8.")

if __name__ == "__main__":
    main()