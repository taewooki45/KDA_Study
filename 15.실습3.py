# 조건문
id = input('아이디를 입력하세요 :')
password = input('비밀번호를 입력하세요 :')
if password == 'abc':
    print('로그인 완료되었습니다.')
    cash = int(input('쓴 돈 :'))
    if cash >= 100000000:
        print('A++등급')
    elif cash >= 50000000:
        print('A+등급')
    elif cash >= 10000000:
        print('A등급')
    else:
        print('일반등급')
else:
    print('아이디나 비밀번호가 틀렸습니다.')
# 다중, 중첩 조건문
# 로그인을 하고, 
# 사용한 금액이 어느정도인가요?

t = '오늘 점심은...'
cash = int(input('현금'))
card = int(input('0 또는 1'))

if cash > 20000 or card:
    print(f'{t}... 치킨이다')
elif cash > 10000 or card:
    print(f'{t}... 떡볶이이다')
elif cash <= 1000 or card:
    print(f'{t}... 굶는다')
