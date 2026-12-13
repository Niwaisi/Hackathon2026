import random

# 初期設定
MAX_DRAWS = 5

numbers_1 = 0
numbers_2 = 0

history_1 = []
history_2 = []

# ランダム抽選
def draw_number():
    drawn_number = random.randint(1, 7)
    return drawn_number

# 基本得点の計算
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
        point = drawn_number * 6

    elif drawn_number == 7:
        point = drawn_number * 4

    return point


# 特殊能力の処理
def special_effect(drawn_number, player):

    global numbers_1, numbers_2 #変数内処理

    # 1：強奪
    if drawn_number == 1:

        if player == 1:
            steal = min(10, numbers_2)
            numbers_1 += steal
            numbers_2 -= steal

        elif player == 2:
            steal = min(10, numbers_1)
            numbers_2 += steal
            numbers_1 -= steal

        print(f"【強奪】相手から{steal}点を奪った！")

    # 2：破壊
    elif drawn_number == 2:

        if player == 1:
            damage = min(20, numbers_2)
            numbers_2 -= damage

        elif player == 2:
            damage = min(20, numbers_1)
            numbers_1 -= damage

        print(f"【破壊】相手の得点を{damage}点減らした！")

    # 5：逆転ボーナス
    elif drawn_number == 5:

        if player == 1 and numbers_1 < numbers_2:
            numbers_1 += 20
            print("【逆転】20点追加！")

        elif player == 2 and numbers_2 < numbers_1:
            numbers_2 += 20
            print("【逆転】20点追加！")

        else:
            print("逆転ボーナスの条件を満たしていません。")

    else:
        print("特殊能力なし")


# フィーバー判定
def check_fever(history):

    if history.count(7) >= 3:
        return True

    else:
        return False


# 現在の得点と履歴を表示
def show_status():

    print("------------------------------")
    print("1Pの履歴:", history_1)
    print("1Pの得点:", numbers_1)

    print("2Pの履歴:", history_2)
    print("2Pの得点:", numbers_2)
    print("------------------------------")


# 1回分の抽選処理
def play_turn(player):

    global numbers_1, numbers_2

    # 抽選回数の確認
    if player == 1 and len(history_1) >= MAX_DRAWS:
        return

    if player == 2 and len(history_2) >= MAX_DRAWS:
        return

    drawn_number = draw_number()

    point = calculate_point(drawn_number)

    print(f"\n{player}Pの抽選結果:", drawn_number)
    print("基本得点:", point)

    # 履歴の保存と基本得点の加算
    if player == 1:
        history_1.append(drawn_number)
        numbers_1 += point

    elif player == 2:
        history_2.append(drawn_number)
        numbers_2 += point

    # 特殊能力の発動
    special_effect(drawn_number, player)

    # 現在の状況を表示
    show_status()


# 最終得点の計算
def calculate_final_score(history, score):

    if check_fever(history):
        score *= 100000

    return score


# 勝敗判定
def judge_winner(numbers_1, numbers_2):

    if numbers_1 > numbers_2:
        return "1Pの勝ちです！"

    elif numbers_1 < numbers_2:
        return "2Pの勝ちです！"

    else:
        return "引き分けです！"


# ゲームの初期化
def reset_game():

    global numbers_1, numbers_2

    numbers_1 = 0
    numbers_2 = 0

    history_1.clear()
    history_2.clear()


# ゲーム全体の進行
def start_game():

    reset_game()

    print("==============================")
    print("       ランダムバトル")
    print("==============================")

    for i in range(MAX_DRAWS):

        print(f"\n第{i + 1}ラウンド")

        input("1P：Enterキーで抽選")
        play_turn(1)

        input("2P：Enterキーで抽選")
        play_turn(2)

    # フィーバー判定
    print("\n========== 最終結果 ==========")

    if check_fever(history_1):
        print("1P：フィーバー！100000倍！")

    if check_fever(history_2):
        print("2P：フィーバー！100000倍！")

    final_score_1 = calculate_final_score(
        history_1, numbers_1
    )

    final_score_2 = calculate_final_score(
        history_2, numbers_2
    )

    print("1Pの履歴:", history_1)
    print("2Pの履歴:", history_2)

    print("1Pの最終得点:", final_score_1)
    print("2Pの最終得点:", final_score_2)

    print(judge_winner(final_score_1, final_score_2))

    print("==============================")


# このファイルを直接実行した場合のみ起動
if __name__ == "__main__":

    while True:

        start_game()

        choice = input("\n再戦しますか？ (y/n): ")

        if choice.lower() != "y":
            break