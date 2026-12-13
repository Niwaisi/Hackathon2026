import customtkinter as tk
import subprocess
import logic as lg

sel_sum = 0
debug_num = 0
count1 = 0
count2 = 0
p1_sum = 0
p2_sum = 0
cel_btn_ct = 0
sin_sig = 0
p1_history = []
p2_history = []

dinamic_mode = False

def judge_winner_out(numbers_1, numbers_2,root):
    global debug_num
    global count1
    global count2
    global sel_sum
    global cel_btn_ct
    cel_btn_ct += 1
    #if cel_btn_ct >= 2:
        #label_warning = tk.CTkLabel(root,text = "すでにゲームは終了しています。",font = ("Arial", 15))
        #label_warning.pack()
   # else:
    if debug_num >= sel_sum*2:
        if numbers_1 > numbers_2:
            label_winner = tk.CTkLabel(root,text = "1Pの勝ちです！",font = ("Arial", 32),bg_color = "#FF662D")
            label_winner.place(x = 150, y = 300)
            return label_winner

        elif numbers_1 < numbers_2:
            label_winner = tk.CTkLabel(root,text = "2Pの勝ちです！",font = ("Arial", 32),bg_color = "#95D4FF")
            label_winner.place(x = 150, y = 300)
            return label_winner
        else:
            label_winner = tk.CTkLabel(root,text = "引き分けです！",font = ("Arial", 32))
            label_winner.place(x = 150, y = 300)
            return label_winner

def output_num1(root):
    global p1_sum
    global debug_num
    global count1
    global sel_sum
    if count1 >= sel_sum:
        label_winner = tk.CTkLabel(root,text = "1Pは引き終えています。\n2Pの数字を決定してください。",font = ("Arial", 15))
        label_winner.place(x = 20, y = 230)
        return label_winner
    else:
        if dinamic_mode == True:
            num1 = lg.calculate_point()
        else:
            num1 = lg.draw_number()
        print(num1)
        debug_num += 1
        p1_sum += num1
        count1 += 1
        p1_history.append(num1)
        label_num1 = tk.CTkLabel(root,text = "Sample",font= ("Arial",1))
        label_num1.place(x = 1000 , y = 1000)
        label_num1.place_forget()
        label_num1 = tk.CTkLabel(root,text = p1_sum ,font = ("Arial", 80))
        label_num1.place(x = 90 , y = 70)
        judge_winner_out(p1_sum, p2_sum, root)
        label_p1_hs = tk.CTkLabel(root,text = p1_history,font = ("Arial", 13))
        label_p1_hs.place(x = 80, y = 160)
        print("1p:" , p1_history)
        print(num1)
        return label_num1
    

def output_num2(root):
    global p2_sum
    global debug_num
    global count2
    global sel_sum
    if count2 >= sel_sum:
        label_winner = tk.CTkLabel(root,text = "2Pは引き終えています。\n1Pの数字を決定してください。",font = ("Arial", 15))
        label_winner.place(x = 270, y = 230)
        return label_winner
    else:
        if dinamic_mode == True:
            num2 = lg.calculate_point()
        else:
            num2 = lg.draw_number()
        print(num2)
        debug_num += 1
        p2_sum += num2
        count2 += 1
        p2_history.append(num2)
        label_num2 = tk.CTkLabel(root,text = "Sample",font= ("Arial",1))
        label_num2.place(x=1000,y=1000)
        label_num2.place_forget()
        label_num2 = tk.CTkLabel(root,text = p2_sum ,font = ("Arial", 80))
        label_num2.place(x = 320 , y = 70)
        judge_winner_out(p1_sum, p2_sum, root)
        label_p2_hs = tk.CTkLabel(root,text = p2_history,font = ("Arial", 13))
        label_p2_hs.place(x = 310, y = 160)
        print("2p:" , p2_history)
        print(num2)
        return label_num2