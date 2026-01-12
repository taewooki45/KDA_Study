# 사용자 정의 함수 def
def show_students():
    print('학생 목록 출력')
    print('kim - 90점')
    print('lee - 80점')
    
show_students()

# 조건
# 1. 2번 이상 반복
# 2. while / if 구조 자체가 반복이 된다
# 3. 한 함수가 입력/처리/출력 -> 나누기 
# 4. 한 번 고치면 여러 곳을 고쳐야 한다.

""" def 함수이름(a, b -> 매개변수):
    실행할 문장
    
함수이름(매개변수) """

def add(a,b):  # a,b 는 매개변수, 파라미터
    print(a+b)  # 연산을 하고, 가지고있음 필요에 의해서 반환
    

add(3,4)
print(add(4,4))










#가변인자 argument=인자 // #return이 있는 함수 // 없는 함수 잘 다져놓기
def total(*args) :  
    print(args)
print(total('나여'))
print(total(1,2,3,4)) # 튜플 - 불변성

def sum_all(*nums):  
    total = 0
    for n in nums:
        total += n
    return total
print(sum_all(1,2,3,4,5))

# 가변 딕셔너리
def show_info(**kwargs):
    print(kwargs)

def show_info(**info):
    for k,v in info.items():
        print(k, ':', v)
show_info(name='kim',socre=[80,90],grade='b')

def example(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)
    
example(1,2,3,4,name='김병철')

# 업앤다운 -> 로또번호 -> 가위바위보

# 전역변수 / 지역변수
""" 
import random
def game(c) #먼저 선언해주기
    c = 0 #지역 변수

c = 0 # 전역변수
n = 0 # 전역변수
while
for
if
game(c,n)
    game(a,b)
    random.random
elif
    game()
     """
    
    
def add(a,b):
    return a+b

print(add('hi','yo'))

""" x= 10
def func1():  # 연산만 할 수 있도록하던지 담는건 오류
    x += 1
    return x
func1() """
#immutable 변경할 수 없는 vs mutable 변경할 수 있는
#숫자,문자,튜플,byte - 변경 불가
# 리스트 딕셔너리, 셋 - 변경가능

data1 = {'x':10}
def func3(s):
    s['x'] +=1
func3(data1)
print(data1)  # 원본 수정가능

""" data2 = {'x':10}
def func4(s):
    data3 = s.copy
    data3['x'] += 1
    return data3

func4(data2)
print(data2)
 """