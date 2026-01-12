# 중첩 for문
for dan in range(2,5):
    print(dan,'단')
    for num in range(1,10):
        print(f'{dan} x {num} = {dan*num}')
        
# 별짓기 이중for문

""" n = int(input('층 입력'))
for i in range(1,n+1):
    for j in range(n):
        continue
    print(('*' * i)) """
    
""" n = int(input('층 입력'))
for i in range(1,n+1):
    print(' '*(i-1),end='')
    for j in range(n,0,-1):
        print('*',end='')  """
        
""" n = int(input('층 입력'))
for i in range(n):
    print(f"i={i}")
    for j in range(n):
        print(f"j={j}")
        print(' ' * (n-i),end='')
    for j2 in range(n-i,0,-1):
        print(f"j2={j2}")
        print('*' * i,end='')
    print() """
        
""" n = int(input('층 입력'))
for i in range(1,n+1):
    print(f'{n}층 입니다.')
    for i in range """

""" for i in range(1,6):
    for j in range(1,6-i):
        print(' ', end='')
    print('*'*(2*i-1)) """
    
    
""" n = int(input('층 입력'))    
for i in range(1,n+1):
    print(f'{i}층')
    for j in range(n,0,-1):
        print(' '*(j-i) + '*'*j, end='') """
        
""" star = int(input('몇층 찍으실껀가요?'))
for i in range(star+1):
    for j in range(star+1):
        if 
        print() """

""" n = int(input('층 입력'))
for i in range(n):
    for j in range(n):
        if i == j:
            print(' '*(j) + '*' * (n-j))

n = int(input('층 입력'))
for i in range(n):
    for j in range(n):
        if i == j:
            print(' '*(n-j-1) + '*' * (j*2+1)) """
    
    
""" n = int(input('층 입력'))
for i in range(n):
    for j in range(n):
        if i == j:
            print(' '*(j) + '*'*(n-j)) """
            
n = int(input('a'))
for i in range(n,0,-1):
    for j in range(n-i):
        print(' ',end='')
    for j in range(i):
        print('*', end='')
    print()