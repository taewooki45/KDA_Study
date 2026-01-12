import random
import os

filename = "hangman_ranking.txt"

# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()

# 2) 파일에서 랭킹 불러오기 -> [[coin, name], [coin, name], ...]
ranking = []

f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()  # 줄 끝 개행 제거 // 
    if line == "":
        continue

    parts = line.split(",")   # ["3", "철수"]
    if len(parts) != 2:
        continue

    coin_str = parts[0].strip()
    name = parts[1].strip()

    # coin가 숫자인지 간단히 확인
    if coin_str.isdigit():
        coin = int(coin_str)
        ranking.append([coin, name])

# 3) 기존 TOP5 출력
ranking.sort(reverse=True)  # coin(시도횟수) 기준 오름차순 정렬 (리스트 첫 값 기준)
print("\n===== 기존 랭킹 TOP 5 =====")
if len(ranking) == 0:
    print("아직 랭킹 기록이 없습니다.")
else:
    top = ranking[:5]
    for i in range(len(top)):
        print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
print("==========================\n")

# 단어리스트
word_data = {
    "과일": {
        "쉬움": [ # 5글자
            "apple", "melon", "lemon", "grape", "peach", 
            "berry", "mango", "olive", "guava", "prune"
        ],
        "보통": [ # 7글자
            "avocado", "coconut", "apricot", "kumquat", "pumpkin", 
            "rhubarb", "currant", "lychees", "papayas", "raisins"
        ],
        "어려움": [ # 10글자 (또는 그 이상)
            "strawberry", "watermelon", "blackberry", "grapefruit", "clementine", 
            "cantaloupe", "gooseberry", "persimmons", "elderberry", "youngberry"
        ]
    },
    "동물": {
        "쉬움": [ # 5글자
            "tiger", "zebra", "panda", "koala", "eagle", 
            "shark", "camel", "sheep", "hippo", "snake"
        ],
        "보통": [ # 7글자
            "giraffe", "dolphin", "penguin", "hamster", "leopard", 
            "ostrich", "buffalo", "gorilla", "raccoon", "meerkat"
        ],
        "어려움": [ # 10글자
            "chimpanzee", "rhinoceros", "woodpecker", "salamander", "chinchilla", 
            "kingfisher", "wildebeest", "cottontail", "rottweiler", "guineafowl"
        ]
    },
    "나라": {
        "쉬움": [ # 5글자
            "korea", "japan", "china", "spain", "italy", 
            "india", "egypt", "chile", "kenya", "ghana"
        ],
        "보통": [ # 7글자
            "germany", "vietnam", "belgium", "denmark", "hungary", 
            "ireland", "morocco", "ukraine", "finland", "ecuador"
        ],
        "어려움": [ # 10글자
            "bangladesh", "kazakhstan", "uzbekistan", "kyrgyzstan", "luxembourg", 
            "madagascar", "mozambique", "mauritania", "seychelles", "tajikistan"
        ]
    }
}

while True:
    try:
        select = int(input('1)게임 시작 2)랭킹 보기 3)규칙 보기 4)관리자 모드 5) 종료 : '))
    except:
        print('숫자를 입력하세요')
        continue
    if select == 1:
        while True:
            s_topic = input('주제를 선택하세요 (과일 / 동물 / 나라) : ')
            if s_topic in word_data:
                break
            print('나와있는 주제만 입력해주세요.')
        while True:
            s_level = input('난이도를 선택하세요 (쉬움 / 보통 / 어려움) : ')
            if s_level in word_data[s_topic]:
                break
            print('나와있는 난이도만 입력해주세요')
        # 입력값 받고 딕셔너리 키 값 선택하기 
        select_word = word_data[s_topic][s_level]
        # 주제와 난이도 선택 후 랜덤값 지정
        answer_word = random.choice(select_word)
        
        coin = 10 # 목숨
        try_answer = []
        rank = []
        # 난이도 별 단어 표시 방안 
        display_answer = ['_'] * len(answer_word)
        
        
        print(f'{s_topic} / {s_level} 게임을 시작합니다. (글자수 : {len(answer_word)})')
        while True:
            print(f'[단어] : {display_answer}')
            print(f'[남은목숨] : {coin}')
            print(f'[시도한 글자] : {try_answer}')
            
            # 무조건 소문자로 입력받기
            t_answer = input('글자 입력(1개) : ').lower() 
                  
            # 예외처리에 해당될 경우 코인 차감 없음
            if len(t_answer) > 1:                   #입력 글자수가 1개가 아닌 경우
                print('한 글자만 입력해주세요.')
                continue
            elif not (t_answer.isalpha() and t_answer.isascii()):            #영어 알파벳이 아닌 다른 문자일 경우
                print('알파벳을 입력해주세요.')
                continue
            elif t_answer in try_answer:
                print('이미 시도한 글자입니다.')
                continue
            
            try_answer.append(t_answer)
     
            # 입력 값이 정답에 포함될 경우
            if t_answer in answer_word:
                for i, c in enumerate(answer_word):
                    if c == t_answer:
                        display_answer[i] = t_answer
            else:
                coin -= 1 # 정답이 아닐 경우 목숨 차감 
                
            #게임 승리 패배
            if '_' not in display_answer:
                print('정답입니다! 승리하셨습니다!')
                # 닉네임 입력 받고 랭킹에 추가
                name = input("닉네임을 입력하세요: ").strip()
                if name == "":
                    name = "익명"

                ranking.append([coin, name])
                
                # 6) txt 파일에도 즉시 저장(한 줄 추가)
                f = open(filename, "a", encoding="utf-8")
                f.write(f"{coin},{name}\n")
                f.close()
                
                break  
            
            if coin == 0: 
                print('패배하셨습니다!') # 코인 0개일 경우 패배와 정답 출력 후 게임 나가기
                print(f'정답은 {answer_word} 였습니다.')
                break
        

        
            
    elif select == 2:
        # 7) 정렬 후 TOP5 출력
        ranking.sort(reverse=True)

        print("\n===== 랭킹 TOP 5 =====")
        top = ranking[:5]
        for i in range(len(top)):
            print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
        print("==========================")
        continue
    elif select == 3:
        print(''' 행맨게임은 주제와 난이도 선택 후 랜덤으로 주어진 단어를 한글자씩 입력해서 맞추는 게임입니다.
              제한횟수안에 빠르게 맞추실수록 점수가 높으니 최대한 빨리 맞춰보세요!''')
        continue
    elif select == 4:
        admin = input('랭킹을 초기화 하고 싶으시다면 관리자 비밀번호 4자리를 입력해주세요 : ')
        if admin == '0405':
            while True:
                s = int(input('1) 게임 내 랭킹 초기화 2) 저장파일까지 랭킹 초기화 : '))
                if s == 1:
                    ranking = [] # 리스트 초기화
                    break
                if s == 2:
                    ranking = [] # 리스트 초기화
                    f = open(filename, "w", encoding="utf-8")
                    f.close()
                    print("랭킹이 초기화되었습니다.")
                    break
        else:
            print("비밀번호가 틀렸습니다.")
        continue
    else:
        break
        
            
            
        
        
            