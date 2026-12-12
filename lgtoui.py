import customtkinter as tk
import subprocess
import logic as lg

debug_num = 0

def output_num1(root):
    num1 = lg.numbers_1
    label_num1 = tk.CTkLabel(root,text = num1 ,font = ("Arial", 60))
    label_num1.place(x = 100 , y = 100)
    debug_num += 1
    return label_num1

def output_num2(root):
    num2 = lg.numbers_2
    label_num2 = tk.CTkLabel(root,text = num2 ,font = ("Arial", 60))
    label_num2.place(x = 330 , y = 100)
    debug_num += 1
    return label_num2