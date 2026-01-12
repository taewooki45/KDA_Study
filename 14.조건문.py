# 조건문 (shift tab 반대로 들여쓰기) (alt shift a 주석처리)
""" if 조건1: #True
    수행할 문장
elif 조건2:
    수행할 문장
else:
    수행할 문장 """
    
score = 50
if score > 60:
    print('합격입니다.')
# 체력테스트 하나의 조건만 부합하면 "체력 테스트에 합격하셨습니다."

score1 = 59
score2 = 70

if score1 or score2 > 60:
    print("체력 테스트에 합격하셨습니다!")

if score2 >= 60:
    print('A등급')
elif score2 >= 60:
    print('합격입니다.')
    
if score2 >= 60:
    print('A등급')
if score2 >= 60:
    print('합격입니다.')
    
if score1 >= 60:
    print('합격입니다.')
else: 
    print('불합격입니다.')
    
if score2 >= 70:
    print('A등급')
elif score2 >= 60:
    print('합격입니다.')
else:
    print('불합격입니다.')
    
# 중첩 조건문
골프 = 65
if 골프 >= 60:
    print('1차 합격입니다.')
    print('2차 심사 준비하세요.')
    if 골프 <= 60:
        print('2차 합격입니다.')
    else:
        print('2차 불합격입니다.')
else: print('1차 불합격입니다.')