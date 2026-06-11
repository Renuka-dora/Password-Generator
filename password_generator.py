import tkinter as tk
import random
import string
root = tk.Tk()
root.geometry("400x300")
root.title("Password Generator")

def generate_password():
    length = int(entry.get())
    characters = string.ascii_letters+string.digits+string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    label.config(text=password)
    
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(label.cget("text"))
    
label = tk.Label(root,text="Click Generate",font=("Arial",14))
label.pack(pady=20)
tk.Label(root,text="Password Length").pack()
entry=tk.Entry(root)
entry.pack(pady=10)
entry.insert(0,"12")

button = tk.Button(root,text="Generate Password",command=generate_password)
button.pack(pady=20)

tk.Button(root,text="Copy to Clipboard", command=copy_password).pack(pady=10)
root.mainloop()