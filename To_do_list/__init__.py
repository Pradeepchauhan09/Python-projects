class TaskManager:

    def __init__(self):
        self.tasks = []

    def add_initial_tasks(self):
        total = int(input("How many tasks do you want to add: "))
        for i in range(1, total + 1):
            task = input(f"Enter task {i}: ")
            self.tasks.append(task)
        print("\nInitial tasks added successfully!")

    def add_task(self):
        task = input("Enter task to add: ")
        self.tasks.append(task)
        print(f"Task '{task}' added successfully.")

    def update_task(self):
        old_task = input("Enter task name to update: ")
        if old_task in self.tasks:
            new_task = input("Enter new task name: ")
            index = self.tasks.index(old_task)
            self.tasks[index] = new_task
            print("Task updated successfully.")
        else:
            print("Task not found.")

    def delete_task(self):
        task = input("Enter task to delete: ")
        if task in self.tasks:
            self.tasks.remove(task)
            print("Task deleted successfully.")
        else:
            print("Task not found.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")

    def run(self):
        print("------- Welcome To Task Management System -------")
        self.add_initial_tasks()

        while True:
            print("\nChoose an option:")
            print("1 - Add Task")
            print("2 - Update Task")
            print("3 - Delete Task")
            print("4 - View Tasks")
            print("5 - Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.update_task()
            elif choice == 3:
                self.delete_task()
            elif choice == 4:
                self.view_tasks()
            elif choice == 5:
                print("Thank you for using Task Manager!")
                break
            else:
                print("Invalid choice. Try again!")


# Object creation
tm = TaskManager()
tm.run()

# def task():
#     tasks=[]
#
#     print("------- Welcome To The Task Management-------")
#
#     total_tsk=int(input("how many task you want add: "))
#     for i in range(1,total_tsk+1):
#         task_name=input(f"Enter the task{i} = ")
#         tasks.append(task_name)
#
#     print(f'Today\'s task are\n {tasks}')
#
#     while True:
#         operation=int(input("Enter\n 1-Add\n2-update\n3-delete\n4-view\n5-exit/stop"))
#         if operation==1:
#             add=input("Enter task you want to add: ")
#             tasks.append(add)
#             print(f'task {add} has been added successfully')
#         elif operation==2:
#             updated_val=input("Enter the task name you want to update: ")
#             if updated_val in tasks:
#                 up=input("Enter the new task: ")
#                 ind=tasks.index(updated_val)
#                 tasks[ind]=up
#                 print(f'task successfully updated {up}')
#             else:
#                 print(f"there is no task that matches {updated_val}")
#         elif operation==3:
#             delete_val=input("Enter a task you want to delete: ")
#             if delete_val in tasks:
#                 ind=tasks.index(delete_val)
#                 del tasks[ind]
#                 print(f"task has been deleted {delete_val}")
#             else:
#                 print(f'there is no such task {delete_val}')
#         elif operation==4:
#             for i in range(len(tasks)):
#                 print(f"{i+1}:{tasks[i]}")
#         elif operation==5:
#             print("thank you!")
#             break
#         else:
#             print("Invalid Input")
#
# task()