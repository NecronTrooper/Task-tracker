import datetime
import json
import os 

tasks = []

class Task:
   id:int
   description:str
   status:str 
   created_at:datetime
   updated_at:datetime

   def __init__(self, id, description, status, created_at, updated_at):
       self.id = id
       self.description = description
       self.status = status
       self.created_at = created_at
       self.updated_at = updated_at

def add_task():
      '''
      1. Get task description from user
      2. Create a new task object with the provided description and default status "In Progress"
      3. Append the new task to the list of tasks
      4. Serialize the updated list of tasks to JSON and save it to a file
      '''
      task_description = input("Enter task description: ")
      new_task = Task(id=len(tasks), 
                      description=task_description, 
                      status="In Progress", 
                      created_at=datetime.datetime.now(), 
                      updated_at=datetime.datetime.now())
      tasks.append(new_task)
      with open("tasks.json", "w") as file:
          json.dump([t.__dict__ for t in tasks], file, default=str, indent=4)

def delete_task():
    task_id = int(input("Enter task ID to delete: "))
    tasks.pop(task_id)
    if os.path.exists("tasks.json"):
        with open("tasks.json", "w") as file:
            json.dump([t.__dict__ for t in tasks], file, default=str, indent=4)     
    pass

def update_task():
    pass

def view_tasks_in_progress():
    pass

def view_completed_tasks():
    pass

def view_uncompleted_tasks():
    pass

def change_task_status():
    pass

def view_tasks():
    if os.path.exists("tasks.json"):
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
            for task in tasks:
                print(f" ID: {task['id']}\n Description: {task['description']}\n Status: {task['status']}\n Created At: {task['created_at']}\n Updated At: {task['updated_at']}")
    else:
        print("No tasks found.")
    

'''
check if JSON file exists, if it does then read data from file and deserialize it to List
if file does not exist then create empty List 

deserialize data from JSON

pack data in LIST
after every change in List serialize data to JSON and save in file

'''

if os.path.exists("tasks.json"):
      with open("tasks.json", "r") as file:
         tasks = json.load(file)



print("Hello, I am your task manager!" \
"\nSelect an option: " \
"\n1. Add a task " \
"\n2. Delete task" \
"\n3. Update task" \
"\n4. View tasks" \
"\n5. View tasks in progress" \
"\n6. View completed tasks" \
"\n7. View uncompleted tasks" \
"\n8. Change task status" \
"\n0. Exit")

input_choice = input("Enter your choice: ")

while input_choice != "0":
    match input_choice:
        case "1":
            add_task()  # done
        case "2":
            delete_task()   # done
        case "3":
            update_task()  
        case "4":
            view_tasks()   # done
        case "5":   
            view_tasks_in_progress()
        case "6":
            view_completed_tasks()
        case "7":
            view_uncompleted_tasks()
        case "8":
            change_task_status()
        case "0":
            print("Exiting the task manager. Goodbye!")
    input_choice = input("Enter your choice: ")
