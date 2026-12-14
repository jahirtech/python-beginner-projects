# To-Do List Application: Build a basic to-do list application
# where users can add, edit, and delete tasks.

# =======================
#       Task Class
# =======================

from typing import Self


class Task:
    def __init__(self,task_id, title, description, priority, status, due_date ,completed= True):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.due_date = due_date
        self.completed = completed
        


# =======================
#  Task Manager Class
# =======================
    
class TaskManager:
    def __init__(self):
        self.tasks = []
        
    def add_task(self, task):
        self.tasks.append(task)
        
    def edit_task(self, index, new_task):
        if 0 <= index < len(self.tasks):
            self.tasks[index] = new_task
        else:
            print("Invalid task index.")
            
    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
        else:
            print("Invalid task index.")
            
    def view_tasks(self):
        for i, task in enumerate(self.tasks):
            status = "Completed" if task.completed else "Pending"
            print(f"{i}. {task.title} - {task.description} - Priority: {task.priority} - Due: {task.due_date} - Status: {status}")
    
    def search_tasks(self, search_term):
        found_tasks = [task for task in self.tasks if search_term.lower() in task.title.lower() or search_term.lower() in task.description.lower()]
        if found_tasks:
            for i, task in enumerate(found_tasks):
                status = "Completed" if task.completed else "Pending"
                print(f"{i}. {task.title} - {task.description} - Priority: {task.priority} - Due: {task.due_date} - Status: {status}")
        else:
            print("No tasks found matching the search term.")

# =======================   
#      Main Function
# =======================
   
def main():
    task_manager = TaskManager()
    
    while True:
        print("\nTo-Do List Application")
        print("1. Add Task")
        print("2. Edit Task")
        print("3. Delete Task")
        print("4. View Tasks")
        print("5. Search Tasks")
        print("6. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            priority = input("Enter task priority (Low, Medium, High): ")
            due_date = input("Enter task due date (YYYY-MM-DD): ")
            completed = input("Is the task completed? (yes/no): ").lower() == 'yes'
            task = Task(len(task_manager.self.tasks), title, description, priority, "Pending" if not completed else "Completed", due_date, completed)
            task_manager.add_task(task)
            print("Task added successfully.")
            
        elif choice == '2':
            index = int(input("Enter the index of the task to edit: "))
            title = input("Enter new task title: ")
            description = input("Enter new task description: ")
            priority = input("Enter new task priority (Low, Medium, High): ")
            due_date = input("Enter new task due date (YYYY-MM-DD): ")
            completed = input("Is the task completed? (yes/no): ").lower() == 'yes'
            new_task = Task(index, title, description, priority, "Pending" if not completed else "Completed", due_date, completed)
            task_manager.edit_task(index, new_task)
            print("Task edited successfully.")
            
        elif choice == '3':
            index = int(input("Enter the index of the task to delete: "))
            task_manager.delete_task(index)
            print("Task deleted successfully.")
            
        elif choice == '4':
            print("\nCurrent Tasks:")
            task_manager.view_tasks()

        elif choice == '5':
            search_term = input("Enter search term: ")
            task_manager.search_tasks(search_term)
            
        elif choice == '6':
            print("Exiting the program.")
            break
            
        else:
            print("Invalid choice. Please try again.")
            

# ======================
# Run the Application
# ======================
if __name__ == "__main__":
    
    main()
    
    