# while문을 사용해서
# 1번을 누르면 '게임시작'
# 2 를 누르면 '게임 종료'

""" c = int(input('번호를 입력하세요'))
while True:
    if c == 1:
        print('게임시작')
        c = int(input('번호를 입력하세요'))
    elif c == 2:
        print('게임종료')
        break
    else:
        print('게임 중')
        c = int(input('번호를 입력하세요')) """
        
while True:
    c = int(input('번호를 입력하세요'))
    if c == 1:
        print('게임시작')
    elif c == 2:
        print('게임종료')
        break