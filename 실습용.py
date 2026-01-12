""" rank = [[1,2,3,4,5,6],[2,3,4,5,6,],[0,'c']]
print(rank)
rank = []
print(rank) """

""" N_rank =[]
for i in rank:
    print(i)
    for j in i:
        N_rank.append(j) """
        
        
""" print(N_rank)
 """
""" for i in range(len(N_rank)):
    if len(N_rank) <= 5:
        N_rank.sort()
        print(N_rank) """
        
        #print(f'{i+1}위 {i[1::2]} {rank[::2]}회')    
        
        
""" a = '123'
list= []
for i in a:
    list.append(i)
print(f'십의자리 {list[0]}{list[1]}') """

""" list = [['a',2],['b',1]]
print(list([0][1])) """

""" import random
c = ['가위','바위','보']
a = random.choice(c)
print(a) """

""" a = 10
print(a)

def add(a,b):
    return a + b

print(add(3,4)) """

""" list=[]
list.sort() """

""" for i in range(6):
    print(i)
    
print(i) """

""" list = [[12,2,3,4,5,6],[14],[23,24,25]]
print(len(list[0])) """

""" sr = '200'
print(sr[:-1]) """
import random
while True:
    try:
        l = int(input('1. 쉬움(1~50), 2. 보통(1~100), 3. 어려움(1~500) :'))
        if l == 1:
            r = random.randint(1,50)
        elif l == 2:
            r = random.randint(1,100)
        elif l == 3:
            r = random.randint(1,500)
        else:
            print('1,2,3 중에 골라주세요')
            continue
        break
    except ValueError:
        print('숫자만 입력해주세요')
        continue