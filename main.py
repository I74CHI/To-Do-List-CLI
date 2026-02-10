# main.py

from utils.operations import *

while True:
    showMenu()
    try:
        choice = getUserChoice()
    except ValueError:
        print("\nChoose from listed options only...")
        continue
    if choice == 1:
        addTask()
        
    elif choice == 2:
        displayTasks()
        
    elif choice == 3:
        removeTask()
        
    elif choice == 4:
        print("\nExiting...")
        break
    else:
        print("\nEnter a valid option !")



    
