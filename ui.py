import customtkinter as tk
import subprocess
import trying as module1
import logic as lg
import lgtoui as out

root = tk.CTk()
root.geometry("540x300")
root.title("ランダムバトル")
root.resizable(False,False)

#label = tk.CTkLabel(root,text=module1.text_a)
#label.pack(pady=20)

def choose_p1():
    #module1.print_texta(root)
    out.output_num1(root)

def choose_p2():
    #module1.print_textb(root)
    out.output_num2(root)

btn1p = tk.CTkButton(
    root,
    text = "1Pの数字を抽選",
    fg_color = "#FF4B04",
    #top_fg_color = "#FF4B04",
    hover_color = "#FF0612",
    command = choose_p1,font = ("Arial", 22))
btn1p.place(x = 50,y = 160)

btn2p = tk.CTkButton(
    root,
    text = "2Pの数字を抽選",
    fg_color = "#3795FF",
    #top_fg_color = "#3795FF",
    hover_color = "#530FFF",
    command = choose_p2,font = ("Arial", 22))
btn2p.place(x = 280,y = 160)

label_p1 = tk.CTkLabel(root,text = "履歴 : " + str(out.p1_history),font = ("Arial", 13))
label_p1_hs = tk.CTkLabel(root,text = out.p1_history,font = ("Arial", 13))
label_p1.place(x = 50, y = 130)
label_p1_hs.place(x = 90, y = 130)

label_p2 = tk.CTkLabel(root,text = "履歴 : " + str(out.p2_history),font = ("Arial", 13))
label_p2_hs = tk.CTkLabel(root,text = out.p2_history,font = ("Arial", 13))
label_p2.place(x = 280, y = 130)
label_p2_hs.place(x = 320, y = 130)
#if out.debug_num == 2:
   #label_winner = tk.CTkLabel(root,text = out.judge_winner,font = ("Arial", 200))
   #label_winner.place(x = 150,y = 250)
    #else:
        #label_winner = tk.CTkLabel(root,text = "判定できません。")
        #label_winner.place(x = 150,y = 250)

root.mainloop()
