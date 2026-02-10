# operation.py

tasks = []

print("Welcome to To-Do App")
# Main menu
def showMenu():
    print("""
      1. Add Task
      2. View Tasks
      3. Delete Task
      4. Exit

Enter your choice:
""")
    return 0

def getUserChoice():
    choice = int(input())
    return choice

def addTask():
   tasks.append(input("\nEnter your task: "))

def displayTasks():
    sl = 1
    print("\nYour Tasks")
    for i in tasks:
        print(f"{sl}. {i}")
        sl += 1
    return 0

def removeTask():
        displayTasks()
        try:
            remove =  int(input("\nWhich task you want to remove?\n"))
            if not tasks:
                print("No tasks!")
                return 0
            remove -= 1
            print(f"{tasks[remove]} Deleted..")
            del tasks[remove]
        except IndexError:
            print("\nChoose from listed tasks only...")
            removeTask()
        except ValueError:
            print("\nChoose from listed tasks only...")
            removeTask()