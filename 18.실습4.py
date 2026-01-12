# 구구단
# for문 연산을 위해서 작성하고...
# input을 통해서 몇 단 입력할까요?

n = int(input('몇 단 입력할까요?'))
for i in range(1,10):
    print(f'{n} * {i} = {n*i}')