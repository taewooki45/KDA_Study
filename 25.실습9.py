import random # 내장라이브러리 호출

def game_start(): # 난이도 선택 함수 정의
    while True:
        try:
            l = int(input('1. 쉬움(1~50), 2. 보통(1~100), 3. 어려움(1~500) :')) # 난이도 선택
            if l == 1:
                r = random.randint(1,50) # 1~50 중 랜덤 숫자 결정 
            elif l == 2:
                r = random.randint(1,100)# 1~100 중 랜덤 숫자 결정 
            elif l == 3:
                r = random.randint(1,500)# 1~500 중 랜덤 숫자 결정 
            else:
                print('1,2,3 중에 골라주세요') # 1,2,3 외 숫자 입력시 선택할 때까지 반복
                continue
            break
        except ValueError:
            print('숫자만 입력해주세요') # 숫자 외 문자나 다른 타입 입력시 알림 표시 
            continue
            
    # 난이도 선택 이후 값 맞추기
    ch = 0      # 시도횟수
    while True:
        ch += 1 # 반복할 때 마다 시도 1회씩 추가
        try:
            select = int(input('숫자를 입력하세요')) # 숫자만 입력가능하도록 예외처리 
        except ValueError:
            print('숫자만 입력해주세요')
            continue
        # 정답일 경우 알림과 랭킹 저장
        if select == r:
            print(f'정답입니다! {r}이였고, 시도횟수는 {ch}번 이었습니다.')
            name = input('이름을 입력하세요')
            rank.append([ch, name])
            # 재도전 여부 확인하기
            while True: 
                re = input('다시도전?(Y/N) :').upper() # 소문자로 적어도 대문자로 입력받기
                if re == 'Y': # 다시 도전할 경우 game_start 재귀
                    game_start()
                    return
                elif re == 'N': # 재도전 안할 경우 메뉴로 이동하기
                    return
                else:
                    print('Y 또는 N만 입력해주세요') # Y와 N 값이 아닌 다른 값을 넣었을 경우 올바른 값을 넣을때까지 재반복
                                    
        elif select > r:
            print('Down')
                                    
        elif select < r:
            print('Up')
        # 시도횟수 5회일 경우 십의자리 힌트 보여주기
        if ch == 5:
            sr = str(r)
            if r < 100 and r > 10:
                print(f'힌트! 십의 자리는 {sr[:-1]} 입니다.')
            elif r > 100:
                print(f'힌트! 십의 자리는 {sr[:-1]} 입니다.')
            elif r < 10:
                print('힌트! 십의자리는 0 입니다.')    
# 메뉴 입력 함수
def input_key() :
    return int(input('1) 게임 시작, 2) 랭킹보기, 3) 설명서, 4) 관리자 모드, 5) 게임 종료 :'))             
                   
ch = 0
rank = [] # 랭킹 리스트
while True:
    menu = input_key()
    # 게임 시작
    if menu == 1:
        game_start()
    # 랭킹 조회
    elif menu == 2:
        print('명예의 전당 (5위까지 출력)')
        for i in range(len(rank)):
            if len(rank) <= 5:
                rank.sort()
                print(f'{i+1}위 {rank[i][1]} {rank[i][0]}회')           
            elif len(rank) > 5:
                rank.sort()
                for k in range(5):
                    print(f'{i+1}위 {rank[i][1]} {rank[i][0]}회')
    # 설명서        
    elif menu == 3:
        print('이 게임은 숫자 범위 내 랜덤으로 정해진 숫자를 맞추는 게임입니다.\n정해진 숫자보다 입력한 숫자가 낮다면 UP이라는 답변을\n정해진 숫자보다 입력한 숫자가 높다면 Down이라는 답변을 주고\n시도 횟수가 최대한 적게 빠르게 정해진 값을 맞춰보세요.')
    # 관리자모드 
    elif menu == 4:
        while True:
            select = int(input('1) 랭킹 초기화, 2) 5위 이후 랭킹 조회'))
            # 랭킹 초기화
            if select == 1:
                rank = []
                break
            # 5위 이후 랭킹 조회
            elif select == 2:
                for i in range(5,len(rank)): #6위부터 조회
                    rank.sort()
                    print(f'{i+1}위 {rank[i][0]} {rank[i][1]}회')
                break
    # 게임종료하기 
    else:
        print('게임 종료')
        break

    
                
