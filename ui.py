import customtkinter as tk
import subprocess
import trying as module1

root = tk.CTk()
root.geometry("500x300")
root.title("ランダムバトル")
root.resizable(False,False)

btn1p = tk.CTkButton(
    root,
    text = "1Pの数字を抽選",
    fg_color = "#FF4B04",
    #top_fg_color = "#FF4B04",
    hover_color = "#FF0612",
    command = module1.print_texta)
btn1p.place(x = 50,y = 200)
btn2p = tk.CTkButton(
    root,
    text = "2Pの数字を抽選",
    fg_color = "#3795FF",
    #top_fg_color = "#3795FF",
    hover_color = "#530FFF",
    command = module1.print_textb)
btn2p.place(x = 300,y = 200)

root.mainloop()
