import random
def result_gyb(user_atk,com_atk):
    if user_atk == com_atk:
        return '무승부!'
    elif (user_atk == '바위' and com_atk == '가위') or (user_atk == '보' and com_atk =='바위') or (user_atk == '가위' and com_atk =="보"):
        return '승리!'
    else:
        return '패배!'
    
def result_mzb(user_atk,com_atk):
    if user_atk == com_atk:
        return '무승부!'
    elif (user_atk == '묵' and com_atk == '찌') or (user_atk == '빠' and com_atk =='묵') or (user_atk == '찌' and com_atk =="빠"):
        return '승리!'
    else:
        return '패배!'
    
def game_three():
    win = 0
    lose = 0
    c = ['가위','바위','보']
    while True:
        user = input('가위/바위/보 :')
        com  = random.choice(c)
        result = result_gyb(user_atk=user,com_atk=com)
        if result == '승리!':
            win += 1
            print('승리!')
        elif result == '패배!':
            lose += 1
            print('패배!')
        else:
            print('무승부!')
            
        if win == 2:
            print('플레이어 승리!')
            break
        elif lose == 2:
            print('플레이어 패배!')
            break
c = ['가위','바위','보']
a = random.choice(c)
d = ['묵', '찌', '빠']
e = random.choice(d)
win = 0
lose = 0
draw = 0
while True:
    select = int(input('1) 게임시작 2) 게임종료 : '))
    if select == 1:
        while True:
            select = int(input('1) 3판 2선 게임 2) 단판 게임 3) 묵찌빠 4) 그만하기 : '))
            if select == 1:
                game_three()
                    
            if select == 2:
                while True:
                    a = random.choice(c)
                    b = input('가위/바위/보 :')
                    if b == '보':
                        if a == '가위':
                            lose += 1
                            print('패배!')
                        elif a == '바위':
                            win += 1
                            print('승리!')
                        else:
                            print('무승부!')
                        
                    elif b == '바위':
                        if a == '가위':
                            win += 1
                            print('승리!')
                        elif a == '보':
                            lose += 1
                            print('패배!')
                        else:
                            print('무승부!')
                    elif b == '가위':
                        if a == '보':
                            win += 1
                            print('승리!')
                        elif a == '바위':
                            lose += 1
                            print('패배!')
                        else:
                            print('무승부!')
                    if win == 1:
                        print('플레이어 승리!')
                        break
                    elif lose == 1:
                        print('플레이어 패배!')
                        break
            if select == 3:
                turn = ''
                print('가위바위보 시작')
                while True:
                    a = random.choice(c)
                    b = input('가위바위보 :')
                    win1 = (b == '바위' and a == '가위') or (b == '보' and a =='바위') or (b == '가위' and a =="보")
                    draw = b == a
                    lose1 = (a == '바위' and b == '가위') or (a == '보' and b=='바위') or (a == '가위' and b =="보")
                    if win1:
                        print('승!')
                        turn = '플레이어'
                        break
                    elif lose1:
                        print('패!')
                        turn = '컴퓨터'
                        break
                    else:
                        print('다시!')
                        continue
                print('묵찌빠 시작')
                while True:
                    print(f'{turn} 공격!')
                    com = random.choice(d)
                    user = input('묵/찌/빠 : ')
                    win2 = (user == '묵' and com == '찌') or (user == '빠' and com =='묵') or (user == '찌' and com =="빠")
                    mookzzibba = user == com
                    lose2 = (com == '묵' and user == '찌') or (com == '빠' and user =='묵') or (com == '찌' and user =="빠")
                    
                    if mookzzibba:
                        print(f'{turn} 승리!')
                        break
                    
                    if win2:
                        turn = '플레이어'
                        print(f'{turn} 에게 공격권이 넘어갑니다.')
                    else:
                        turn = '컴퓨터'
                        print(f'{turn} 에게 공격권이 넘어갑니다.')
            if select == 4:
                break
    if select == 2:
        break
    
    
    