import random

numbers_1 = 0
numbers_2 = 0
history_1 = []
history_2 = []


def draw_number():
    drawn_number = random.randint(1,7)
    return drawn_number

def calculate_point(drawn_number):
    if drawn_number == 1:
        point = drawn_number * 2
    elif drawn_number == 2:
        point = drawn_number * 4
    elif drawn_number == 3:
        point = drawn_number * 9
    elif drawn_number == 4:
        point = drawn_number * 8
    elif drawn_number == 5:
        point = drawn_number * 5
    elif drawn_number == 6:
        point = drawn_number *6
    elif drawn_number == 7:
        point = drawn_number *4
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
