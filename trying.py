import customtkinter as tk
#import ui
#app = tk.CTk()

text_a="Aの文章です！"
text_b="Bの文章です！"

#label = tk.CTkLabel(root,text=text_a)
#label.pack(pady=20)

def print_texta(parent):
    label = tk.CTkLabel(parent,text=text_a,font = ("Arial", 20))
    label.place(x = 70 , y = 100)
    return label

def print_textb(parent):
    label = tk.CTkLabel(parent,text=text_b,font = ("Arial", 20))
    label.place(x = 320 , y = 100)
    return label