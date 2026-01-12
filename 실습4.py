t = '오늘 점심은...'
cash = int(input('현금 :'))
card = int(input('카드가 없다면 0, 카드가 있다면 1 :'))

if cash >= 20000 or card:
    print(f'{t} 치킨이다')
elif cash >= 10000 :
    print(f'{t} 떡볶이이다')
elif cash <= 1000 :
    print(f'{t} 굶는다')