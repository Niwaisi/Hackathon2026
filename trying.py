import customtkinter as tk
#import ui
app = tk.CTk()

text_a="Aの文章です！"
text_b="Bの文章です！"

#label = tk.CTkLabel(root,text=text_a)
#label.pack(pady=20)

def print_texta():
    label = tk.CTkLabel(app,text="Aの関数です")
    label.pack()

def print_textb():
    label = tk.CTkLabel(app,text=text_b)
    label.pack()
    return(1)