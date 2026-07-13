import tkinter as tk
import random
import string

def generate_password():
    length = int(length_entry.get())

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password = password + random.choice(characters)

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# Main Window
window = tk.Tk()
window.title("Password Generator")
window.geometry("350x220")

# Heading
title = tk.Label(window, text="Password Generator", font=("Arial", 16))
title.pack(pady=10)

# Password Length
length_label = tk.Label(window, text="Enter Password Length")
length_label.pack()

length_entry = tk.Entry(window)
length_entry.pack()

# Button
generate_button = tk.Button(window, text="Generate Password", command=generate_password)
generate_button.pack(pady=10)

# Output
password_label = tk.Label(window, text="Generated Password")
password_label.pack()

password_entry = tk.Entry(window, width=30)
password_entry.pack()

window.mainloop()