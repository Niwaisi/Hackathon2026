import random

numbers_1 = 0
numbers_2 = 0
history_1 = []
history_2 = []


def draw_number():
    drawn_number = random.randint(1,7)
    return drawn_number

def calculate_point(dice):
    if dice == 1:
        point = dice * 2
    elif dice == 2:
        point = dice * 4
    elif dice == 3:
        point = dice * 9
    elif dice == 4:
        point = dice * 8
    elif dice == 5:
        point = dice * 5
    elif dice == 6:
        point = dice *6
    elif dice == 7:
        point = dice *4
    return point

def check_fever(history):

    if len(history) == 3 and all(x == 7 for x in history):
        return True
    else:
        return False
    
def calculate_score(history):
    score = 0

    for dice in history:
        score += calculate_point(dice)
    if check_fever(history):
        score *= 100000
    return score

def judge_winner(numbers_1, numbers_2):
    if numbers_1 > numbers_2:
        return "1Pの勝ちです！"

    elif numbers_1 < numbers_2:
        return "2Pの勝ちです！"
    else:
        return "引き分けです！"
