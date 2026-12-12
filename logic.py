import random

history = []  #最初に空のリストを用意する
history_1 = []
numbers_1 = 0
numbers_2 = 0


for i in range(5):
    dice = random.randint(1, 10)
    if dice == 1:
        dice *= 2
    numbers_1 = numbers_1 + dice
    history.append(dice)  # ← 2. 出た数字をリストの末尾に追加する

    print("これまでの履歴:", history)  #リストの中身を表示する
print("合計:", numbers_1)


for i in range(5):
    dice = random.randint(1, 10)
    if dice == 1:
        dice *= 2
    numbers_2 = numbers_2 + dice
    history_1.append(dice)  #出た数字をリストの末尾に追加する

    print("これまでの履歴:", history_1)  #リストの中身を表示する

print("合計:", numbers_2)

if numbers_1 > numbers_2:
    print("1Pの勝ちです！")
elif numbers_1 == numbers_2:
    print("引き分けです！")
else:
    print("2Pの勝ちです！")
