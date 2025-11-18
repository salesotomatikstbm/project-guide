# To-Do List Application
def todo_list():
    # Initialize empty to-do list
    tasks = []
    
    print("=== TO-DO LIST ===")
    
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Mark Complete")
        print("4. Remove Task")
        print("5. Exit")
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            # Add new task
            new_task = input("Enter new task: ")
            if new_task.strip():  # Check if task is not empty
                tasks.append({"task": new_task, "completed": False})
                print("Task added successfully!")
            else:
                print("Task cannot be empty!")
            
        elif choice == '2':
            # View all tasks
            if not tasks:
                print("No tasks in your list!")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else " "
                    print(f"{i}. [{status}] {task['task']}")
                    
        elif choice == '3':
            # Mark task as complete
            if not tasks:
                print("No tasks to mark complete!")
            else:
                # Show tasks first
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else " "
                    print(f"{i}. [{status}] {task['task']}")
                
                task_input = input("\nEnter task number to mark complete: ")
                if task_input.isdigit():
                    task_num = int(task_input)
                    if 1 <= task_num <= len(tasks):
                        tasks[task_num-1]["completed"] = True
                        print("Task marked as complete!")
                    else:
                        print("Invalid task number!")
                else:
                    print("Please enter a valid number!")
                    
        elif choice == '4':
            # Remove task
            if not tasks:
                print("No tasks to remove!")
            else:
                # Show tasks first
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✓" if task["completed"] else " "
                    print(f"{i}. [{status}] {task['task']}")
                
                task_input = input("\nEnter task number to remove: ")
                if task_input.isdigit():
                    task_num = int(task_input)
                    if 1 <= task_num <= len(tasks):
                        removed_task = tasks.pop(task_num-1)
                        print(f"Task '{removed_task['task']}' removed!")
                    else:
                        print("Invalid task number!")
                else:
                    print("Please enter a valid number!")
                    
        elif choice == '5':
            print("Goodbye! Stay productive!")
            break
            
        else:
            print("Invalid choice! Please try again.")

# Run the to-do list
todo_list()