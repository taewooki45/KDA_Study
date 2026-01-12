import random
save = []

def start():
    while True:
        menu = input("1) 추첨(자동) 2) 추첨(수동) 3) 이력 보기 4) 종료: ")
        if menu == "1":
            rand_auto()
        elif menu == "2":
            rand_halfauto()
        elif menu == "3":
            rank_search()
        else:
            quit()
    
def rand_auto():
    lotto = []
    while len(lotto) < 6:
        a = random.randint(1,45)
        if a not in lotto:
            lotto.append(a)
    lotto.sort()
    print("추천 로또번호 : " , end = "")
    for x in range(len(lotto)):
        print(lotto[x], end = " ")
    save.append(lotto.copy())
    lotto = []
    print()
    
def rand_halfauto():
    lotto = []
    while len(lotto) < 6:
        select = int(input('1부터 45까지 숫자를 입력해주세요. 수동을 끝내고 싶다면 0을 눌러주세요'))
        if 1<= select <=45 and select not in lotto:
            lotto.append(select)
        elif select == 0:
            while len(lotto) < 6:
                a = random.randint(1,45)
                if a not in lotto:
                    lotto.append(a)
    lotto.sort()
    print("고른 로또번호 : " , end = "")
    for x in range(len(lotto)):
        print(lotto[x], end = " ")
    save.append(lotto.copy())
    lotto = []
    print()
    
def rank_search():
    for y in range(len(save)):
        print(f"{y+1}회" , end = " ")
        for i in range(6):
            print(save[y][i], end = " ")
        print()

def quit():
    exit()
    
start()
    
    
    
    
""" lotto = []
save = []
while True:
    menu = input("1) 추첨(자동) 2) 추첨(수동) 3) 이력 보기 4) 종료: ")
    if menu == "1":
        while len(lotto) < 6:
            a = random.randint(1,45)
            if a not in lotto:
                lotto.append(a)
        lotto.sort()
        print("추천 로또번호 : " , end = "")
        for x in range(len(lotto)):
            print(lotto[x], end = " ")
        save.append(lotto)
        lotto = []
        print()
    elif menu == "2":
        while len(lotto) < 6:
            select = int(input('1부터 45까지 숫자를 입력해주세요. 수동을 끝내고 싶다면 0을 눌러주세요'))
            if 1<= select <=45 and select not in lotto:
                lotto.append(select)
            elif select == 0:
                while len(lotto) < 6:
                    a = random.randint(1,45)
                    if a not in lotto:
                        lotto.append(a)
        lotto.sort()
        print("고른 로또번호 : " , end = "")
        for x in range(len(lotto)):
            print(lotto[x], end = " ")
        save.append(lotto)
        lotto = []
        print()
        
    elif menu == "3":
        for y in range(len(save)):
            print(f"{y+1}회" , end = " ")
            for i in range(6):
                print(save[y][i], end = " ")
            print()
    else:
        break
 """
