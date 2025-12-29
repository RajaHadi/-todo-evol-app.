import sys
from src.services.task_manager import TaskManager

class CLI:
    def __init__(self):
        self.task_manager = TaskManager()

    def display_menu(self):
        print("\n=== Todo Console App ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Exit")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Select an option: ")

            if choice == "1":
                self.handle_add_task()
            elif choice == "2":
                self.handle_view_tasks()
            elif choice == "3":
                self.handle_update_task()
            elif choice == "4":
                self.handle_delete_task()
            elif choice == "5":
                self.handle_mark_complete()
            elif choice == "6":
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Invalid option, please try again.")

    def handle_add_task(self):
        description = input("Enter task description: ")
        try:
            task = self.task_manager.add_task(description)
            print(f"Task added: [{task.id}] {task.description}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_tasks(self):
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(f"[{task.id}] [{task.status.name}] {task.description}")

    def handle_update_task(self):
        try:
            task_id = int(input("Enter Task ID: "))
            description = input("Enter new description: ")
            self.task_manager.update_task(task_id, description)
            print(f"Task [{task_id}] updated.")
        except ValueError as e:
            if "invalid literal" in str(e):
                 print("Error: Invalid Input. Please enter a numeric ID.")
            else:
                 print(f"Error: {e}")
        except KeyError as e:
             print("Error: {}".format(str(e).strip("'")))

    def handle_delete_task(self):
        try:
            task_id = int(input("Enter Task ID: "))
            self.task_manager.delete_task(task_id)
            print(f"Task [{task_id}] deleted.")
        except ValueError:
             print("Error: Invalid Input. Please enter a numeric ID.")
        except KeyError as e:
             print("Error: {}".format(str(e).strip("'")))

    def handle_mark_complete(self):
        try:
            task_id = int(input("Enter Task ID: "))
            self.task_manager.mark_complete(task_id)
            print(f"Task [{task_id}] marked as COMPLETED.")
        except ValueError:
            print("Error: Invalid Input. Please enter a numeric ID.")
        except KeyError as e:
            print("Error: {}".format(str(e).strip("'")))
