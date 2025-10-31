import json
import datetime
from time import sleep
sleep_time = 0.4

class Task:
    def __init__(self,title,description,due_date=None,status="incomplete"):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status

    def show_info(self):
        return f"title: {self.title}, description: {self.description}, date: {self.due_date}, status:{self.status}"

    def mark_completed(self):
        self.status = "completed"

    def get_task_type(self):
        return "general task"

    def dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "status": self.status,
        }

class PersonalTask(Task):
    def __init__(self,title,description,due_date,category,status="incomplete"):
        super().__init__(title,description,due_date,status)
        self.category = category
    def get_task_type(self):
        return "Personal Task"
    def dict(self):
        info = super().dict()
        info["category"] = self.category
        return info

class WorkTask(Task):
    def __init__(self,title,description,due_date,priority,status="incomplete"):
        super().__init__(title,description,due_date,status)
        self.priority = priority
    def get_task_type(self):
        return "Work Task"
    def dict(self):
        info = super().dict()
        info["priority"] = self.priority
        return info

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def save_tasks(self):
        with open("tasks.json","w") as file:
            json.dump([task.dict() for task in self.tasks],file,indent=4 )
    def load_tasks(self):
        try:
            with open("tasks.json","r") as file:
                tasks_data = json.load(file)
                for data in tasks_data:
                    if "category" in data:
                        task=PersonalTask(data["title"],data["description"],data["due_date"],data["category"],data["status"])
                    elif "priority" in data:
                        task=WorkTask(data["title"],data["description"],data["due_date"],data["priority"],data["status"])
                    else:
                        task=Task(data["title"],data["description"],data["due_date"],data["status"])
                    self.tasks.append(task)
        except FileNotFoundError:
            pass
    def add_task(self,task):
        self.tasks.append(task)
        self.save_tasks()

    def delete_task(self,index):
        try:
            self.tasks.pop(index)
            self.save_tasks()
        except IndexError:
            print("invalid task number")

    def show_tasks(self):
        if not self.tasks:
            print("no tasks available")
        else:
            for i , task in enumerate(self.tasks,start=1):
                print(f"{i} --> \n{task.show_info()}\nTask Type --> {task.get_task_type()}")
                print("\t________")

    def mark_completed(self,index):
        try:
            if 0 <= index < len(self.tasks):
                self.tasks[index].mark_completed()
                self.save_tasks()
        except IndexError:
            print("invalid task number")

    def update_due_date(self, index, new_date):
        try:
            if 0 <= index < len(self.tasks):
                self.tasks[index].due_date = new_date
                self.save_tasks()
        except IndexError:
            print("invalid task number")

    def update_task(self, index, new_title, new_description):
        try:
            if 0 <= index < len(self.tasks):
                self.tasks[index].title = new_title
                self.tasks[index].description = new_description
                self.save_tasks()
        except IndexError:
            print("invalid task number")



def main():
    manager = TaskManager()
    while True:
            print("***********************")
            print("1. Add task")
            print("2. Delete task")
            print("3. Show tasks")
            print("4. Update due date")
            print("5. Mark task as completed")
            print("6. Edit task")
            print("7. Quit")
            print("***********************")
            sleep(sleep_time)
            try:
                choice = int(input("Enter your choice: "))
                sleep(sleep_time)
                if choice == 1:
                    sleep(sleep_time)
                    print("///////////////////////")
                    task_type = input("Enter task type(personal/work/general): ").lower()
                    print("\t________")
                    title = input("Enter task title: ")
                    print("\t________")
                    description = input("Enter task description: ")
                    print("\t________")
                    due_date = input("Enter task due date: ")
                    print("\t________")
                    if not due_date:
                        due_date = str(datetime.date.today())
                    if task_type == "personal":
                        category = input("Enter task category(family,sports,....): ")
                        print("\t________")
                        task = PersonalTask(title,description,due_date,category)
                        manager.add_task(task)
                        sleep(sleep_time)
                        print(">>>>>>.Added successfully.<<<<<<")
                        print("///////////////////////")
                        sleep(sleep_time)
                    elif task_type == "work":
                        priority = input("Enter task priority(high,medium,low): ")
                        print("\t________")
                        task = WorkTask(title,description,due_date,priority)
                        manager.add_task(task)
                        sleep(sleep_time)
                        print(">>>>>>.Added successfully.<<<<<<")
                        print("///////////////////////")
                        sleep(sleep_time)
                    else:
                        task = Task(title,description,due_date)
                        manager.add_task(task)
                        sleep(sleep_time)
                        print(">>>>>>.Added successfully.<<<<<<")
                        print("///////////////////////")
                        sleep(sleep_time)
                elif choice == 2:
                    print("///////////////////////")
                    sleep(sleep_time)
                    manager.show_tasks()
                    print("\t________")
                    sleep(sleep_time)
                    index = int(input("Enter task number to delete: ")) -1
                    print("\t________")
                    sleep(sleep_time)
                    manager.delete_task(index)
                    sleep(sleep_time)
                    print(">>>>>>.Deleted successfully.<<<<<<")
                    print("///////////////////////")
                    sleep(sleep_time)
                elif choice == 3:
                    print("///////////////////////")
                    sleep(sleep_time)
                    manager.show_tasks()
                    sleep(sleep_time)
                    print("///////////////////////")
                    sleep(sleep_time)
                elif choice == 4:
                    print("///////////////////////")
                    sleep(sleep_time)
                    manager.show_tasks()
                    sleep(sleep_time)
                    index = int(input("Enter task number to update: "))-1
                    print("\t________")
                    sleep(sleep_time)
                    new_date = input("Enter new due date: ")
                    print("\t________")
                    sleep(sleep_time)
                    manager.update_due_date(index,new_date)
                    print(">>>>>>.Edited successfully.<<<<<<")
                    print("///////////////////////")
                    sleep(sleep_time)
                elif choice == 5:
                    print("///////////////////////")
                    sleep(sleep_time)
                    manager.show_tasks()
                    sleep(sleep_time)
                    index =int(input("Enter task number to mark as completed: ")) -1
                    print("\t________")
                    sleep(sleep_time)
                    manager.mark_completed(index)
                    print(">>>>>>.Marked as completed already.<<<<<<")
                    print("///////////////////////")
                    sleep(sleep_time)
                elif choice == 6:
                    print("///////////////////////")
                    sleep(sleep_time)
                    manager.show_tasks()
                    sleep(sleep_time)
                    index = int(input("What task do you want to edit?")) - 1
                    print("\t________")
                    sleep(sleep_time)
                    new_title = input("Enter new title")
                    print("\t________")
                    sleep(sleep_time)
                    new_description = input("Enter new description")
                    print("\t________")
                    sleep(sleep_time)
                    manager.update_task(index,new_title,new_description)
                    print(">>>>>>.Edited successfully.<<<<<<")
                    print("///////////////////////")
                    sleep(sleep_time)
                elif choice == 7:
                    sleep(sleep_time)
                    print("///////////////////////")
                    print("Thank you for using this program!")
                    print("///////////////////////")
                    break
                else:
                    print("Invalid choice")
            except ValueError:
                print("Invalid choice")
main()