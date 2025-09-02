from tkinter import *
import messagebox
tasks=[]

try:
    dosya = open("tasks.txt", "r")
    for satir in dosya:
        tasks.append(satir.strip())  # satır sonundaki \n kaldır
    dosya.close()
except FileNotFoundError:
    tasks = []  # dosya yoksa boş liste

def add_new_task():
    task_window = Toplevel(window)
    task_window.title("Add New Task")
    task_window.geometry("250x150")

    #entry alanı
    entry = Entry(task_window, width=25)
    entry.pack(pady=10)

    def save_task():
        task = entry.get()
        if task:
            tasks.append(task)
            dosya = open("tasks.txt", "a", encoding="utf-8")
            dosya.write(task + "\n")
            dosya.close()
            messagebox.showinfo("Task Added", "Task Added Successfully")
            task_window.destroy()

    save_button = Button(task_window, text="Save", command=save_task)
    save_button.pack(pady=5)

global task_listbox
def show_tasks():
    global task_listbox
    show_tasks_window = Toplevel(window)
    show_tasks_window.title("Tasks")
    show_tasks_window.geometry("250x150")

    task_listbox = Listbox(show_tasks_window, width=30, height=10)
    task_listbox.pack(pady=10)

    for task in tasks:
        task_listbox.insert(END, task)

def delete_task():
    global task_listbox
    global show_tasks_window
    show_tasks_window = Toplevel(window)
    secilen = task_listbox.curselection()
    if secilen:
        index = secilen[0]
        tasks.pop(index)
        task_listbox.delete(index)
        messagebox.showinfo("Task Deleted", "Task Deleted Successfully")
        show_tasks_window.destroy()

        with open ("tasks.txt", "w", encoding="utf-8") as dosya:

            for gorev in tasks:
                dosya.write(gorev + "\n")





window = Tk()
window.geometry("300x450")
window.title("To Do List App")
window.iconphoto(False, PhotoImage(file="newlogo.png"))


logo = PhotoImage(file="newlogo.png")
logo_label = Label(window, image=logo,pady= 75)
logo_label.pack()

show_tasks_button = Button(window, text="Show Tasks", bg="green", fg="white", activebackground="green", activeforeground="white", pady=15, command=show_tasks)
show_tasks_button.place(relx=0.5, rely=0.35, anchor=CENTER, width=150, height=50)


add_task_button = Button(window, text="Add New Text", bg="green", fg="white", activebackground="green", activeforeground="white", command=add_new_task)
add_task_button.place(relx=0.5, rely=0.5, anchor=CENTER, width=150, height=50)

delete_task_button = Button(window, text="Delete Tasks", bg="green", fg="white", activebackground="green", activeforeground="white", command=delete_task)
delete_task_button.place(relx=0.5, rely=0.65, anchor=CENTER, width=150, height=50)























window.mainloop()

