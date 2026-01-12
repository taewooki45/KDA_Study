import random

def start():
    while True:
        select = int(input('1) 게임시작 2) 게임종료 : '))
        if select == 1:
            while True:
                select = int(input('1) 3판 2선 게임 2) 단판 게임 3) 묵찌빠 4) 그만하기 : '))
                if select == 1:
                    game_three()
                elif select == 2:
                    game_one()
                elif select == 3:
                    winner = ''
                    game_mzb(winner)
                elif select == 4:
                    break
        else:
            break

def result_gyb(user_atk,com_atk):
    if user_atk == com_atk:
        return '무승부!'
    elif (user_atk == '바위' and com_atk == '가위') or (user_atk == '보' and com_atk =='바위') or (user_atk == '가위' and com_atk =="보"):
        return '승리!'
    else:
        return '패배!'
    
def result_mzb(user_atk,com_atk):
    if user_atk == com_atk:
        return '승리!'
    elif (user_atk == '묵' and com_atk == '찌') or (user_atk == '빠' and com_atk =='묵') or (user_atk == '찌' and com_atk =="빠"):
        return '플레이어 승!'
    else:
        return '플레이어 패!'
    
def game_three():
    win = 0
    lose = 0
    c = ['가위','바위','보']
    while True:
        result = play()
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
def game_one():
    win = 0
    lose = 0
    c = ['가위','바위','보']
    while win < 1 or lose < 1:
        result = play()
        if result == '승리!':
            win += 1
            print('승리!')
        elif result == '패배!':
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
def game_mzb(turn): # turn : 이긴사람 턴 표시
    turn = ''
    print('가위바위보 시작')
    c = ['가위','바위','보']
    d = ['묵', '찌', '빠']
    while True:
        result = play()
        if result == '승리!':
            print('승!')
            turn = '플레이어'
            break
        elif result == '패배!':
            print('패!')
            turn = '컴퓨터'
            break
        else:
            print('무승부! 다시')
            continue
    print('묵찌빠 시작')
    while True:         
        print(f'{turn}의 공격 차례')
        user = input('묵/찌/빠 :')
        com  = random.choice(d)
        result = result_mzb(user_atk=user,com_atk=com)
        if result == '승리!':
            print(f'{turn} 승리!')
            break
        elif result == '플레이어 승!':
            turn = '플레이어'
            print(f'{turn} 에게 공격권이 넘어갑니다.')
        else:
            turn = '컴퓨터'
            print(f'{turn} 에게 공격권이 넘어갑니다.')
            
def play():
    c = ['가위', '바위', '보']
    while True:
        user = input('가위/바위/보 : ')
        if user in c: # 오타 방지용 
            break
        print("잘못 입력했습니다.")
        
    com = random.choice(c)
    result = result_gyb(user_atk=user, com_atk=com)
    return result
            
start()
        
        
            
        