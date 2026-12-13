import random

dice = 0
score = 0
point = 0
p1_history = []
p2_history = []

def draw_number():
    global dice
    dice = random.randint(1,7)
    return dice

def calculate_point():
    global dice
    global point
    dice = draw_number()
    if dice == 1:
        point = dice * random.randint(-5,5)
    elif dice == 2:
        point = dice * random.randint(-5,5)
    elif dice == 3:
        point = dice * random.randint(-5,5)
    elif dice == 4:
        point = dice * random.randint(-5,5)
    elif dice == 5:
        point = dice * random.randint(-5,5)
    elif dice == 6:
        point = dice * random.randint(-5,5)
    elif dice == 7:
        point = dice * random.randint(-5,5)
    return point

def check_fever(history):

    if len(history) == 3 and all(x == 7 for x in history):
        return True
    else:
        return False
    
def calculate_score(history):
    global score

    for dice in history:
        score += calculate_point()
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
