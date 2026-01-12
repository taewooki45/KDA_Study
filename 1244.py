import random
lotto = []
save = []
#추첨 코드
def lott():
    while len(lotto) < 6:
            a = random.randint(1,45)
            if a not in lotto:
                lotto.append(a)             # while 안에는 숫자 6개를 뽑는것 까지만!!!
    lotto.sort()
    print("추천 로또번호 : " , end = "")
    for x in range(len(lotto)):
        print(lotto[x], end = " ")
    save.append(lotto)
    lotto[:] = []                  #lotto 리스트를 새로 지정해준다! (삭제식 활용도 가능)
    print()
#이력보기 코드
def cont(): 
    for y in range(len(save)):
        print(f"{y+1}회" , end = " ")
        for i in range(6):
            print(save[y][i], end = " ")
        print()                 #end의 줄 이어주기를 끊어주는 역할
while True:
    menu = input("1) 추첨 2) 이력 보기 3) 종료: ")
    if menu == "1":
        lott()
    if menu == "2":
        cont()
    if menu == "3":
        print("종료합니다.")
        break
