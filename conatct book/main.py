import tkinter as tk
from tkinter import messagebox
import json
import os

FILE = "contacts.json"

# Load contacts
def load_contacts():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as file:
        return json.load(file)

# Save contacts
def save_contacts():
    with open(FILE, "w") as file:
        json.dump(contacts, file, indent=4)

# Refresh Listbox
def refresh_list():
    listbox.delete(0, tk.END)

    for contact in contacts:
        listbox.insert(tk.END, contact["name"])

# Add Contact
def add_contact():

    name = name_entry.get()
    phone = phone_entry.get()
    address = address_entry.get()

    if name == "" or phone == "":
        messagebox.showerror("Error", "Name and Phone required")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "address": address
    })

    save_contacts()
    refresh_list()
    clear_entries()

# Search Contact
def search_contact():

    search = name_entry.get().lower()

    for contact in contacts:

        if contact["name"].lower() == search:

            phone_entry.delete(0, tk.END)
            address_entry.delete(0, tk.END)

            phone_entry.insert(0, contact["phone"])
            address_entry.insert(0, contact["address"])

            return

    messagebox.showinfo("Not Found", "Contact not found")

# Update Contact
def update_contact():

    search = name_entry.get().lower()

    for contact in contacts:

        if contact["name"].lower() == search:

            contact["phone"] = phone_entry.get()
            contact["address"] = address_entry.get()

            save_contacts()
            refresh_list()

            messagebox.showinfo("Success", "Contact Updated")

            return

    messagebox.showinfo("Not Found", "Contact not found")

# Delete Contact
def delete_contact():

    search = name_entry.get().lower()

    for contact in contacts:

        if contact["name"].lower() == search:

            contacts.remove(contact)

            save_contacts()
            refresh_list()
            clear_entries()

            messagebox.showinfo("Deleted", "Contact Deleted")

            return

    messagebox.showinfo("Not Found", "Contact not found")

# Clear Entry Boxes
def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

# Show selected contact
def show_contact(event):

    if listbox.curselection():

        index = listbox.curselection()[0]

        contact = contacts[index]

        clear_entries()

        name_entry.insert(0, contact["name"])
        phone_entry.insert(0, contact["phone"])
        address_entry.insert(0, contact["address"])

# ---------------- GUI ----------------

window = tk.Tk()
window.title("Contact Book")
window.geometry("500x450")

contacts = load_contacts()

tk.Label(window, text="Name").pack()

name_entry = tk.Entry(window, width=40)
name_entry.pack()

tk.Label(window, text="Phone Number").pack()

phone_entry = tk.Entry(window, width=40)
phone_entry.pack()

tk.Label(window, text="Address").pack()

address_entry = tk.Entry(window, width=40)
address_entry.pack(pady=5)

tk.Button(window, text="Add Contact", command=add_contact).pack(fill="x")

tk.Button(window, text="Search Contact", command=search_contact).pack(fill="x")

tk.Button(window, text="Update Contact", command=update_contact).pack(fill="x")

tk.Button(window, text="Delete Contact", command=delete_contact).pack(fill="x")

tk.Label(window, text="Contact List").pack(pady=5)

listbox = tk.Listbox(window, width=50, height=10)
listbox.pack()

listbox.bind("<<ListboxSelect>>", show_contact)

refresh_list()

window.mainloop()