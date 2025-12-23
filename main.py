import tkinter as tk
from tkinter import messagebox
from queue_ds import CallQueue
from call import Call

queue = CallQueue()

def add_call():
    name = entry.get().strip()
    if not name:
        messagebox.showwarning("Input Error", "Enter caller name")
        return

    call = Call(name)
    queue.enqueue(call)
    entry.delete(0, tk.END)
    update_list()

def serve_call():
    call = queue.dequeue()
    if call:
        current_call_label.config(text=f"Serving: {call}")
        update_list()
    else:
        messagebox.showinfo("Info", "No calls in queue")

def update_list():
    listbox.delete(0, tk.END)
    for call in queue.get_all_calls():
        listbox.insert(tk.END, call)
    count_label.config(text=f"Calls Waiting: {queue.size()}")

# GUI setup
root = tk.Tk()
root.title("Mini Call Center Dashboard")
root.geometry("400x400")

tk.Label(root, text="Caller Name").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

tk.Button(root, text="Add Incoming Call", command=add_call).pack(pady=5)
tk.Button(root, text="Serve Call", command=serve_call).pack(pady=5)

current_call_label = tk.Label(root, text="Serving: None", fg="blue")
current_call_label.pack(pady=10)

listbox = tk.Listbox(root, width=40)
listbox.pack(pady=10)

count_label = tk.Label(root, text="Calls Waiting: 0")
count_label.pack(pady=5)

root.mainloop()
