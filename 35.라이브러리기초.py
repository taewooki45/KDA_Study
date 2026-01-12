# math
import math

print("pi =", math.pi)
print("sqrt(25) =", math.sqrt(25))
print("pow(2, 10) =", math.pow(2, 10))
print("ceil(3.14) =", math.ceil(3.14))
print("floor(3.99) =", math.floor(3.99))

#pi = 3.141592653589793
#sqrt(25) = 5.0
#pow(2, 10) = 1024.0
#ceil(3.14) = 4
#floor(3.99) = 3

#random
import random

random.seed(42)

nums = [1, 2, 3, 4, 5]
print("원본:", nums)

# 1) random(): 0.0 ~ 1.0
print("random() =", random.random())

# 2) randint(a, b): a ~ b (양끝 포함)
print("randint(1, 10) =", random.randint(1, 10))

# 3) randrange(start, stop, step): stop 미포함
print("randrange(0, 10, 2) =", random.randrange(0, 10, 2))

# 4) choice(리스트): 하나 뽑기
print("choice(nums) =", random.choice(nums))

# 5) choices(리스트, k=N): 복원추출(중복 가능)
print("choices(nums, k=3) =", random.choices(nums, k=3))

# 6) sample(리스트, k=N): 비복원추출(중복 불가)
print("sample(nums, k=3) =", random.sample(nums, k=3))

# 7) shuffle(리스트): 원본 자체를 섞음(리턴값 None)
random.shuffle(nums)
print("shuffle 후:", nums)

#os
import os

print("현재 작업 폴더:", os.getcwd())

files = os.listdir()
print("현재 폴더 파일/폴더 개수:", len(files))
print("앞 10개:", files[:10])

# 폴더 존재 확인
print("students.csv 존재?", os.path.exists("students.csv"))

import os

BASE_DIR = "demo_os"
os.makedirs(BASE_DIR, exist_ok=True)  # 이미 있으면 에러 없이 통과
print("폴더 생성/확인:", os.path.abspath(BASE_DIR))

import os

path = os.path.join("demo_os", "hello.txt")

# 파일 쓰기(없으면 자동 생성)
with open(path, "w", encoding="utf-8") as f:
    f.write("Hello!\n")
    f.write("파일이 생성되었습니다.\n")

print("파일 생성:", os.path.abspath(path))

# 파일 읽기
with open(path, "r", encoding="utf-8") as f:
    print("---- 파일 내용 ----")
    print(f.read())

# 파일 목록 보기
import os

files = os.listdir("demo_os")
print("demo_os 안의 목록:", files)

# 파일 삭제
import os

target = os.path.join("demo_os", "hello_renamed.txt")

if os.path.exists(target):
    os.remove(target)
    print("파일 삭제 완료:", target)
else:
    print("삭제할 파일이 없음:", target)
    
# 폴더 삭제
import os

# 폴더가 비어있어야 삭제 가능
if os.path.exists("demo_os") and len(os.listdir("demo_os")) == 0:
    os.rmdir("demo_os")
    print("폴더 삭제 완료: demo_os")
else:
    print("폴더가 없거나, 비어있지 않아서 삭제 불가")

# 폴더 안에 남아 있어도 강제로 삭제
import shutil

if os.path.exists("demo_os"):
    shutil.rmtree("demo_os")
    print("폴더 전체 삭제 완료: demo_os")
    
# 데이터타임
import datetime

# 고정된 시간(결과 일정하게)
dt = datetime.datetime(2026, 1, 4, 9, 30, 15)

print("datetime:", dt)
print("year:", dt.year, "month:", dt.month, "day:", dt.day)
print("weekday(월0~일6):", dt.weekday())
print("포맷:", dt.strftime("%Y-%m-%d %H:%M:%S"))

""" datetime: 2026-01-04 09:30:15
year: 2026 month: 1 day: 4
weekday(월0~일6): 6
포맷: 2026-01-04 09:30:15 """

# 날짜붙여서 파일명 만들기
import datetime
import os

now = datetime.datetime.now()
stamp = now.strftime("%Y%m%d_%H%M%S")  # 20260104_093015 같은 형태

folder = "logs"
os.makedirs(folder, exist_ok=True)

filename = f"log_{stamp}.txt"
path = os.path.join(folder, filename)

with open(path, "w", encoding="utf-8") as f:
    f.write(f"생성 시각: {now}\n")
    f.write("로그 시작!\n")

print("로그 파일 생성:", os.path.abspath(path))

# OS + datetime 같이쓰기

import os
import datetime

today = datetime.date.today().strftime("%Y-%m-%d")
folder = os.path.join("reports", today)
os.makedirs(folder, exist_ok=True)

path = os.path.join(folder, "result.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write("오늘의 결과 파일\n")

print("저장 위치:", os.path.abspath(path))

#넘파이
import numpy as np

np.random.seed(42)

a = np.array([10, 20, 30])
print("a:", a)
print("a.shape:", a.shape) 

# arange / reshape
b = np.arange(1, 13).reshape(3, 4)
print("b:\n", b)

# 기본 통계
print("b.sum():", b.sum())
print("b.mean():", b.mean())
print("b.max():", b.max())
print("b.min():", b.min())

# 난수
r1 = np.random.rand(3)          # 0~1
r2 = np.random.randint(1, 11, size=5)  # 1~10
print("rand(3):", r1)
print("randint(1~10, 5개):", r2)

# 몇 행 몇 열
import numpy as np
a = np.array([10, 20, 30])
print(a.shape)   # (3,)

a = np.array([10, 20, 30])

a_1x3 = a.reshape(1, 3)
a_3x1 = a.reshape(3, 1)

print(a_1x3)
print(a_1x3.shape)

print(a_3x1)
print(a_3x1.shape)

import numpy as np
m = np.array([[1, 2, 3], [4, 5, 6]])
print(m)
print(m.shape)   # (2, 3)

# 축 개념

import numpy as np

b = np.arange(1, 13).reshape(3, 4)
print("b:\n", b)

print("전체 합:", b.sum())
print("axis=0(열별 합):", b.sum(axis=0))
print("axis=1(행별 합):", b.sum(axis=1))

print("axis=0(열별 평균):", b.mean(axis=0))
print("axis=1(행별 평균):", b.mean(axis=1))

#브로드 캐스팅

import numpy as np

b = np.arange(1, 13).reshape(3, 4)
print("b:\n", b)

print("전체 합:", b.sum())
print("axis=0(열별 합):", b.sum(axis=0))
print("axis=1(행별 합):", b.sum(axis=1))

print("axis=0(열별 평균):", b.mean(axis=0))
print("axis=1(행별 평균):", b.mean(axis=1))

# 배열 숫자

import numpy as np

a = np.array([10, 20, 30])
print(a + 5)   # [15 25 35]

# 리스트와 넘파이 차이
import numpy as np

lst = [1, 2, 3]
arr = np.array([1, 2, 3])

print("리스트 + 리스트:", lst + lst)      # [1,2,3,1,2,3] (붙이기)
print("배열 + 배열:", arr + arr)          # [2 4 6] (원소별 연산)

# 인덱싱 슬라이싱 필터링
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print("a:", a)

# 인덱싱(하나 선택)
print("a[0]:", a[0])     # 첫 번째 값
print("a[-1]:", a[-1])   # 마지막 값

# 슬라이싱(범위 선택)
print("a[1:4]:", a[1:4]) # index 1 ~ 3
print("a[:3]:", a[:3])   # 처음 ~ index 2
print("a[::2]:", a[::2]) # 한 칸씩 건너뛰기

import numpy as np

b = np.arange(1, 13).reshape(3, 4)
print("b:\n", b)

# 특정 값 하나
print("b[0, 0]:", b[0, 0])   # 1행 1열
print("b[2, 3]:", b[2, 3])   # 3행 4열

# 행 전체
print("첫 번째 행:", b[0])

# 열 전체
print("두 번째 열:", b[:, 1])

# 행 0~1, 열 1~2
print("부분 행렬:\n", b[0:2, 1:3])

# 모든 행 + 마지막 열
print("마지막 열:", b[:, -1])

# 조건식 → True / False 배열 생성
mask = b > 6
print("mask:\n", mask)

# 조건에 맞는 값만 추출
filtered = b[b > 6]
print("6보다 큰 값:", filtered)

c = b.copy()
c[c < 5] = 0
print("5 미만을 0으로 변경:\n", c)

# 5보다 큰 값만 True
mask = b > 5

# 조건 만족 여부를 숫자로 바꿔서 합산
print("열별(조건 만족 개수):", mask.sum(axis=0))
print("행별(조건 만족 개수):", mask.sum(axis=1))

import numpy as np

a = np.array([30, 10, 20])
print("원본 a:", a)

# sort(): 원본을 정렬 (제자리 정렬)
a.sort()
print("a.sort() 후:", a)

# 새로운 배열로 정렬
b = np.array([30, 10, 20])
sorted_b = np.sort(b)
print("np.sort(b):", sorted_b)
print("b 원본:", b)

import numpy as np
b = np.array([[3, 1, 2],
              [6, 5, 4]])

print("원본 b:\n", b)

print("행 기준 정렬(axis=1):\n", np.sort(b, axis=1))
print("열 기준 정렬(axis=0):\n", np.sort(b, axis=0))

import numpy as np
scores = np.array([88, 92, 79])
order = np.argsort(scores)

print("점수:", scores)
print("정렬 인덱스:", order)
print("정렬된 점수:", scores[order])

# 정렬 결측치 판다스 연결

data = np.array([10, 20, np.nan, 30])
print("data:", data)

print("sum:", data.sum())
print("mean:", data.mean())

print("nansum:", np.nansum(data))
print("nanmean:", np.nanmean(data))

mask = np.isnan(data)
print("NaN 위치:", mask)

# NaN을 0으로 치환
clean = data.copy()
clean[np.isnan(clean)] = 0
print("NaN 제거 후:", clean)

import pandas as pd
import numpy as np

arr = np.array([
    [90, 80, np.nan],
    [70, 85, 88]
])

df = pd.DataFrame(arr, columns=["국어", "영어", "수학"])
print(df)

import pandas as pd

df = pd.DataFrame({
    "name": ["Kim", "Lee", "Park", "Choi", "Kim"],
    "score": [90, 75, 90, 60, 88],
    "class": ["A", "A", "B", "B", "A"]
})

print(df)
print("\n--- head(3) ---")
print(df.head(3))

print("\n--- score >= 80 필터 ---")
print(df[df["score"] >= 80])

print("\n--- class별 평균 ---")
print(df.groupby("class")["score"].mean())

# CSV 저장(현재 폴더에 students.csv 생성)
df.to_csv("students.csv", index=False, encoding="utf-8-sig")
print("\nCSV 저장 완료: students.csv")

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 7, 12, 9, 15]

plt.plot(x, y)
plt.title("Simple Line Plot")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df2 = pd.DataFrame({
    "height": [170, 165, 180, 175, 160, 172],
    "weight": [65, 55, 80, 72, 50, 68],
    "score":  [90, 70, 88, 92, 60, 85]
})

# (1) 상관관계 히트맵
corr = df2.corr(numeric_only=True)
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.show()

# (2) 산점도
sns.scatterplot(data=df2, x="height", y="weight", hue="score")
plt.title("Scatter Plot")
plt.show()
