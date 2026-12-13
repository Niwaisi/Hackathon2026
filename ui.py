import customtkinter as tk
import subprocess
import trying as module1
import logic as lg
import lgtoui as out

root = tk.CTk()
root.geometry("540x350")
root.title("数字バトラーーーーーーー")
root.resizable(False,False)

#label = tk.CTkLabel(root,text=module1.text_a)
#label.pack(pady=20)



def decide_count():
    selected_count = entry.get()
    selected_count = int(selected_count)
    out.sel_sum = selected_count
    label_count = tk.CTkLabel(root,text = f"{selected_count}回抽選します。",font = ("Arial", 15))
    label_count.place(x = 200, y = 40)
    #out.cel_btn_ct += 1
    return selected_count

def toggle_mode():
    if cbx.get():
        out.dinamic_mode = True
        print(out.dinamic_mode)
    else:
        out.dinamic_mode = False
        print(out.dinamic_mode)

entry = tk.CTkEntry(root,placeholder_text = "抽選回数を入力")
entry.place(x = 40,y = 10)
btn = tk.CTkButton(root,text = "抽選回数を決定",command = decide_count)
btn.place(x = 200,y = 10)
cbx = tk.CTkCheckBox(root,text = "ダイナミックモード",command = toggle_mode)
cbx.place(x = 370, y = 12)

def choose_p1():
    #module1.print_texta(root)
    out.output_num1(root)

def choose_p2():
    #module1.print_textb(root)
    out.output_num2(root)

btn1p = tk.CTkButton(
    root,
    text = "1Pの数字を抽選",
    fg_color = "#FF0612",
    #top_fg_color = "#FF4B04",
    hover_color = "#FF4B04",
    command = choose_p1,font = ("Arial", 22))
btn1p.place(x = 40,y = 190)

btn2p = tk.CTkButton(
    root,
    text = "2Pの数字を抽選",
    fg_color = "#530FFF",
    #top_fg_color = "#3795FF",
    hover_color = "#3795FF",
    command = choose_p2,font = ("Arial", 22))
btn2p.place(x = 280,y = 190)

label_p1 = tk.CTkLabel(root,text = "履歴 : ",font = ("Arial", 13))
label_p1.place(x = 50, y = 160)

label_p2 = tk.CTkLabel(root,text = "履歴 : ",font = ("Arial", 13))
label_p2.place(x = 280, y = 160)
#if out.debug_num == 2:
   #label_winner = tk.CTkLabel(root,text = out.judge_winner,font = ("Arial", 200))
   #label_winner.place(x = 150,y = 250)
    #else:
        #label_winner = tk.CTkLabel(root,text = "判定できません。")
        #label_winner.place(x = 150,y = 250)

root.mainloop()
