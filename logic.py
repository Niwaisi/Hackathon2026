import random

history = []  #最初に空のリストを用意する
history_1 = []
numbers_1 = 0
numbers_2 = 0


for i in range(3):
    dice = random.randint(1, 7)
    if dice == 1:
        dice *= 2
    if dice  == 2:
        dice *= 4
    if dice  == 3:
        dice *= 9
    if dice  == 4:
        dice *= 8
    if dice  == 2:
        dice *= 5
    if dice  == 2:
       dice *= 6
    if dice  == 2:
        dice *= 4
    
    numbers_1 = numbers_1 + dice
    history.append(dice)  # ← 2. 出た数字をリストの末尾に追加する

    print("これまでの履歴:", history)  #リストの中身を表示する
print("合計:", numbers_1)


for i in range(3):
    dice = random.randint(1, 7)
    if dice == 1:
            dice *= 2
    if dice  == 2:
            dice *= 4
    if dice  == 3:
            dice *= 10
    if dice  == 4:
            dice *= 8
    if dice  == 2:
            dice *= 5
    if dice  == 2:
           dice *= 6
    if dice  == 2:
            dice *= 4
    numbers_2 = numbers_2 + dice
    history_1.append(dice)  #出た数字をリストの末尾に追加する

    print("これまでの履歴:", history_1)  #リストの中身を表示する
print("合計:", numbers_2)


if all(x == 7 for x in history):
    print("フィーバー！全部7なので合計が100000倍！")
    numbers_1 *= 100000  
    print("合計:", numbers_1)


if numbers_1 > numbers_2:
    print("1Pの勝ちです！")
else:
    print("2Pの勝ちです！")



