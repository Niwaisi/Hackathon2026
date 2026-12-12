import customtkinter as tk

root = tk.CTk()

text_a="Aの文章です！"
text_b="Bの文章です！"

def print_texta():
    label = tk.CTkLabel(root,text=text_a)
    label.pack()

def print_textb():
    label = tk.CTkLabel(root,text=text_b)
    label.pack()


print(print_texta())