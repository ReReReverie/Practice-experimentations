# import customtkinter
# import json
# 
# completed=0
# n=1
# Taskstorage="Storage.json"
# data=[]
# 
# def Json_load():
#     try:
#         with open(Taskstorage,"r") as f:
#             data=json.load(f)
#     except:
#         data=[]
# 
# def Json_dump():
#     with open(Taskstorage,"w") as f: 
#         json.dump(data,f,indent=4)
# 
# def add_tasknumber():
#     global n
# 
#     task_text = task_entry.get()
#     
#     if task_text == "":
#         print("No task entered")
#         return
# 
#     n+=1
#     print(n-1)
# 
#     Task=customtkinter.CTkCheckBox(app,text=task_text)
#     Task.grid(row=n,column=0,sticky="w")
# 
#     new_task={
#         "text": task_text,
#         "checkbox":Task
#             }
#     
#     data.append(new_task)
#     Json_dump()
# 
#     task_entry.delete(0, "end")
#     print(data)
# 
# 
# app = customtkinter.CTk()
# app.title("Habit Tracker_v0.1")
# app.geometry("500x600")
# 
# task_entry = customtkinter.CTkEntry(app, width=300,placeholder_text="Enter a new task...")
# task_entry.grid(row=0, column=1, padx=10)
# 
# 
# Add_task=customtkinter.CTkButton(app, text="Add task", command = add_tasknumber)
# Add_task.grid(row=0,column=0,padx=10,pady=10)
# 
# app.mainloop()

functions = []

for i in range(3):
    functions.append(lambda: print(i))

for f in functions:
    f()