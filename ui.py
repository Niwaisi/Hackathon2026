import customtkinter as tk
import subprocess

root = tk.CTk()
root.geometry("500x300")
root.title("ランダムバトル")
root.resizable(False,False)

btn1p = tk.CTkButton(root,text = "1Pの数字を抽選")
btn1p.place(x = 50,y = 150)
btn2p = tk.CTkButton(root,text = "2Pの数字を抽選")
btn2p.place(x = 300,y = 150)

root.mainloop()
