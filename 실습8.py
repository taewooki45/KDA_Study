import random # 내장 라이브러리
""" a = random.randint(1,100) # 1부터 100까지 정수값 반환
print(a) """
a = random.randint(1,100)
b = 0

while True:
    s = int(input('1.게임시작, 2.게임 종료'))
    if s == 1:
        print('게임 시작')
        while True:
            c = int(input('입력'))
            b+=1
            if c >= a:
                print(f'정답입니다! {a}이였고, 시도횟수는 {b}번 이었습니다.')
                break
            else:
                print('틀렸습니다.')
    elif s == 2:
        print('게임 종료')
        break
    