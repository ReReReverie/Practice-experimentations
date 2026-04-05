import customtkinter
import json

Habit_storage="Storagev0.2.json"
data=[]
n=1

def Loadjson():
    global data
    try:
        with open(Habit_storage,"r") as f:
            data=json.load(f)
    except:
            data=[]

def Dumpjson():
    with open(Habit_storage,"w") as f:
        json.dump(data,f,indent=4)

def createcheckbox():
    global n
    Loadjson()
    task_text = task_entry.get()
    
    if task_text == "":
        print("No task entered")
        return
    var=customtkinter.BooleanVar(value=False)

    Task=customtkinter.CTkCheckBox(
        app,
        text=task_text,
        variable=var,
        command=lambda: updateinfo(task_text,var))
    Task.grid(row=n,column=0,sticky="w")
    #Task.pack(pady=10)
    new_task={
    "text": task_text,
    "Progress":var.get(),
    }
    n+=1
    data.append(new_task)
    Dumpjson()
   
def updateinfo(task_text,var):
    for Task in data:
        if Task["text"] == task_text:
            Task["Progress"]=var.get()
            break
    Dumpjson()

def loadtask(data):
    global n
    for Task in data:
        task_text=Task["text"] 
        var=customtkinter.BooleanVar(value=Task["Progress"])    
        Task=customtkinter.CTkCheckBox(
                                        app,
                                        text=task_text,
                                        variable=var,
                                        command=lambda t=task_text, v=var: updateinfo(t, v)
                                        )
        Task.grid(row=n,column=0,sticky="w")
        n+=1


app = customtkinter.CTk()
app.title("Habit Tracker_v0.2")
app.geometry("500x600")

task_entry = customtkinter.CTkEntry(app, width=300,placeholder_text="Enter a new task...")
task_entry.grid(row=0, column=1, padx=10)


Add_task=customtkinter.CTkButton(app, text="Add task", command = createcheckbox)
Add_task.grid(row=0,column=0,padx=10,pady=10)


Loadjson()
loadtask(data)
print(data)
app.mainloop()
