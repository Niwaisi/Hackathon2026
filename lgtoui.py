import customtkinter as tk
import subprocess
import logic as lg

debug_num = 0
count1 = 0
count2 = 0
p1_sum = 0
p2_sum = 0
p1_history = []
p2_history = []

def judge_winner_out(numbers_1, numbers_2,root):
    global debug_num
    global count1
    global count2
    if debug_num == 10:
        if numbers_1 > numbers_2:
            label_winner = tk.CTkLabel(root,text = "1Pの勝ちです！",font = ("Arial", 20))
            label_winner.place(x = 195, y = 250)
            return label_winner

        elif numbers_1 < numbers_2:
            label_winner = tk.CTkLabel(root,text = "2Pの勝ちです！",font = ("Arial", 20))
            label_winner.place(x = 195, y = 250)
            return label_winner
        else:
            label_winner = tk.CTkLabel(root,text = "引き分けです！",font = ("Arial", 20))
            label_winner.place(x = 195, y = 250)
            return label_winner

def output_num1(root):
    global p1_sum
    global debug_num
    global count1
    if count1 == 5:
        label_winner = tk.CTkLabel(root,text = "1Pは引き終えています。\n2Pの数字を決定してください。",font = ("Arial", 15))
        label_winner.place(x = 20, y = 200)
        return label_winner
    else:
        num1 = lg.draw_number()
        debug_num += 1
        p1_sum += num1
        count1 += 1
        p1_history.append(num1)
        label_num1 = tk.CTkLabel(root,text = p1_sum ,font = ("Arial", 80))
        label_num1.place(x = 100 , y = 40)
        judge_winner_out(p1_sum, p2_sum, root)
        print("1p:" , p1_history)
        return label_num1
    

def output_num2(root):
    global p2_sum
    global debug_num
    global count2
    if count2 == 5:
        label_winner = tk.CTkLabel(root,text = "2Pは引き終えています。\n1Pの数字を決定してください。",font = ("Arial", 15))
        label_winner.place(x = 270, y = 200)
        return label_winner
    else:
        num2 = lg.draw_number()
        debug_num += 1
        p2_sum += num2
        count2 += 1
        p2_history.append(num2)
        label_num2 = tk.CTkLabel(root,text = p2_sum ,font = ("Arial", 80))
        label_num2.place(x = 330 , y = 40)
        judge_winner_out(p1_sum, p2_sum, root)
        print("2p:" , p2_history)
        return label_num2