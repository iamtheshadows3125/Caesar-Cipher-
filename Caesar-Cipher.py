import tkinter as tk
from tkinter import messagebox

# Caesar Cipher function
def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result

# Button actions
def encrypt_text():
    try:
        shift = int(shift_entry.get())
        text = input_text.get("1.0", tk.END).strip()
        output = caesar_cipher(text, shift, "encrypt")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, output)
    except ValueError:
        messagebox.showerror("Error", "Shift must be an integer")

def decrypt_text():
    try:
        shift = int(shift_entry.get())
        text = input_text.get("1.0", tk.END).strip()
        output = caesar_cipher(text, shift, "decrypt")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, output)
    except ValueError:
        messagebox.showerror("Error", "Shift must be an integer")

# GUI Window
root = tk.Tk()
root.title("Caesar Cipher GUI")
root.geometry("500x400")
root.resizable(False, False)

# Labels & Inputs
tk.Label(root, text="Enter Text:", font=("Arial", 11)).pack(pady=5)
input_text = tk.Text(root, height=5, width=55)
input_text.pack()

tk.Label(root, text="Shift Value:", font=("Arial", 11)).pack(pady=5)
shift_entry = tk.Entry(root, width=10)
shift_entry.pack()

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Encrypt", width=15, command=encrypt_text).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Decrypt", width=15, command=decrypt_text).grid(row=0, column=1, padx=10)

# Output
tk.Label(root, text="Output:", font=("Arial", 11)).pack(pady=5)
output_text = tk.Text(root, height=5, width=55)
output_text.pack()

# Run GUI
root.mainloop()
