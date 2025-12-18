import tkinter as tk
from tkinter import messagebox

from database import (
    insert_product,
    fetch_products,
    update_product,
    delete_product
)
from threading_utils import run_in_thread


# ---------------- WINDOW SETUP ----------------

root = tk.Tk()
root.title("Product Manager")
root.geometry("650x450")


# ---------------- INPUT FIELDS ----------------

tk.Label(root, text="Product Name").grid(row=0, column=0, padx=10, pady=5)
tk.Label(root, text="Price").grid(row=1, column=0, padx=10, pady=5)

name_entry = tk.Entry(root, width=30)
price_entry = tk.Entry(root, width=30)

name_entry.grid(row=0, column=1)
price_entry.grid(row=1, column=1)


# ---------------- DATA DISPLAY ----------------

product_list = tk.Listbox(root, width=80)
product_list.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

# Cache keeps MongoDB documents aligned with listbox rows
products_cache = []


# ---------------- CRUD OPERATIONS ----------------

def load_products():
    """Fetch and display products"""
    def task():
        global products_cache
        products_cache = fetch_products()

        product_list.delete(0, tk.END)
        for product in products_cache:
            product_list.insert(
                tk.END,
                f"{product['name']} - {product['price']}"
            )

    run_in_thread(task)


def save_product():
    """Insert a new product"""
    def task():
        name = name_entry.get()
        price = price_entry.get()

        if not name or not price:
            messagebox.showerror("Error", "All fields are required")
            return

        insert_product(name, price)
        load_products()

        name_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)

    run_in_thread(task)


def update_selected():
    """Update selected product"""
    def task():
        selection = product_list.curselection()
        if not selection:
            messagebox.showerror("Error", "Select a product")
            return

        product = products_cache[selection[0]]
        update_product(
            product["_id"],
            name_entry.get(),
            price_entry.get()
        )

        load_products()

    run_in_thread(task)


def delete_selected():
    """Delete selected product"""
    def task():
        selection = product_list.curselection()
        if not selection:
            messagebox.showerror("Error", "Select a product")
            return

        product = products_cache[selection[0]]
        delete_product(product["_id"])
        load_products()

    run_in_thread(task)


# ---------------- LIST SELECTION ----------------

def on_select(event):
    """Populate input fields when item is selected"""
    selection = product_list.curselection()
    if not selection:
        return

    product = products_cache[selection[0]]

    name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)

    name_entry.insert(0, product["name"])
    price_entry.insert(0, product["price"])

product_list.bind("<<ListboxSelect>>", on_select)


# ---------------- BUTTONS ----------------

tk.Button(root, text="Save", width=12, command=save_product).grid(row=2, column=0)
tk.Button(root, text="Update", width=12, command=update_selected).grid(row=2, column=1)
tk.Button(root, text="Delete", width=12, command=delete_selected).grid(row=2, column=2)

tk.Button(root, text="Load Products", width=20, command=load_products).grid(
    row=3, column=1, pady=10
)
