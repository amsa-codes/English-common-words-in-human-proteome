import tkinter as tk
from tkinter import messagebox
import main

def search():
    word = entry.get().strip().upper()
    if word == "":
        messagebox.showwarning("Warning", "Please enter a word")
    elif word not in main.W:
        result_label.config(text=f"{word} did not appear in any sequence")
        messagebox.showinfo("Info", f"{word} was not found in the list of common words")
    elif main.D[word] == 0:
        result_label.config(text=f"{word} did not appear in any sequence")
    else :
        result_label.config(text=f"{word} appeared in at least one sequence")
def search_number():
    word = entry.get().strip().upper()
    if word == "":
        messagebox.showwarning("Warning", "Please enter a word")
    elif word not in main.W:
        result_label.config(text=f"{word} did not appear in any sequence")
        messagebox.showinfo("Info", f"{word} was not found in the list of common words")
    elif main.D[word] == 0:
        result_label.config(text=f"{word} did not appear in any sequence")
    else :
        result_label.config(text=f"{word} was found in {main.D[word]} sequences")

def search_occurrence():
    word = entry.get().strip().upper()
    if word == "":
        messagebox.showwarning("Warning", "Please enter a word")
    elif word not in main.W:
        result_label.config(text=f"{word} did not appear in any sequence")
        messagebox.showinfo("Info", f"{word} was not found in the list of common words")
    elif main.D[word] == 0:
        result_label.config(text=f"{word} did not appear in any sequence")
    else :
        result_label.config(text=f"{word} was found in {main.DO[word]} times in sequences")
def show_most_frequent_word():
    mo, wo = main.words_in_proteome.find_most_frequent_word(main.DO)
    result_label.config(text=f"The most frequent word is {wo} with {mo} occurrences")
root = tk.Tk()
root.title("Proteome")
root.geometry("400x300")

tk.Label(root, text="Enter a common word:").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

tk.Button(root, text="Search", command=search).pack(pady=5)
tk.Button(root, text="Search number of proteome sequences", command=search_number).pack(pady=5)
tk.Button(root, text="Search occurrence in proteome", command=search_occurrence).pack(pady=5)
tk.Button(root, text="Show most frequent word", command=show_most_frequent_word).pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
