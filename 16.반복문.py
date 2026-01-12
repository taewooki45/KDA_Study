# 반복문
""" for 변수 in 반복횟수/범위:
    수행할 문장1
    수행할 문장2
    수행할 문장3 """
    
# 숫자를 반환 받는 for문
for i in range(5):
    print(i)
    
# 문자 자체를 반복하는 for문
for i in range(5):
    print('안녕하세요')
    
for i in range(1,6): #(start,end,step)
    print(f'{i}위 입니다.')
    
# 300400500

for i in range(300,501,100):
    print(i, end='')
    

for i in range(3,6):
    print(i*100, end='')
    
# 3의 배수를 100까지만출력하는 코드
# step 3의 배수
# if를 사용한 3의 배수

for i in range(3,100,3):
    print(i)
    
for i in range(3,100):
    if i % 3 == 0:
        print(i)

""" star = int(input('몇층 찍으실껀가요?'))
for i in range(star+1):
    print('*'*i) """

""" star = int(input('몇층 찍으실껀가요?'))
for i in range(star+1):
    print(''*(i) +'*'*(star-i)) """
    
    
'''    
    *   
   ***   
  ***** 
 ********'''

star = int(input('몇층 찍으실껀가요?'))
for i in range(star):
    print(' ' * (star - i - 1) + '*'*(2*i + 1) )