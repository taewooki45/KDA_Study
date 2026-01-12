""" # 자료구조 - 리스트 / 튜플 / 딕셔너리 / 셋
nums = [1,2,3] # 리스트 : 순서가 있고, 값을 변경할 수 있음
num = (1,2,3) # 튜플 : 순서가 있지만, 값 변경 불가
person = {'name1':'강태욱','name2':'홍'} # 딕셔너리 : 이름: 값(키:값)
u = {1,2,3} # 셋 : 중복을 허용하지 않는 구조

# 리스트 
nums = [1,2,3]
print(nums[1]) #2 인덱스
print(nums[2]) #3 인덱스
#값 변경
print(nums)
nums2 = [34,72,23]
print(nums+nums2)
print(nums*3)
print(type(nums))
# 구조 변경 - 리스트 반복문
for n in nums2:
    print(n*3)
    
for i in range(len(nums2)):
    print(i*4) """
    
# 리스트 슬라이싱
nums = [10,20,30,40,50]
print(nums[1:4])
print(nums[:4])
print(nums[1:])
print(nums[::2])
print(nums[::-1])

scores = [70,75,65,43,14] # 시간복잡도 공간복잡도 (O)n
r_scpres = scores[-3:]
print(r_scpres)

# 리스트 메서드 - 도구, 방법
# 리스트 타입 변수.append /리스트.메서드()
nums = []
#nums = 0
nums.append(12) # 12 추가
nums.append('김병철') # 이름 추가
nums.append([10,20]) # 리스트안에 리스트 넣기
print(nums)
# 2차원 리스트 [12, '김병철', [10, 20]] 인덱스 0 = 12, 인덱스1 = 김병철 인덱스2 = [10,20]
print(nums[2][0])
nums.insert(0, 20) # 값 삽입하기 인덱스자리, 넣고싶은 값
print(nums)

nums.extend([10,20]) # 여러개의 값을 리스트형태가 아닌 1차원값으로 넣음
print(nums)
nums.extend('김병철') # 하나씩 분리되서 넣어짐, 있는 그 자체로 넣고 싶다면 대괄호쓰기 
print(nums)

for i in scores:
    if i >= 75:
        nums.append(i)
print(nums)

# 삭제 
nums.remove(20) # 앞에서부터 삭제
print(nums) 
# 삭제2 pop() > 인덱스로
last =nums.pop(2) # [10,20] 저장 후 삭제
nums.pop(3) # 바로 삭제
print(last)
print(nums)
# 삭제3 
del nums[1]
print(nums)
# 삭제4 clear() 모든값 삭제 빈 리스트 반환
""" nums.clear()
print(nums) """
# 리스트 길이 확인 - len
print(len(nums))
# 개수(탐색) - count
print(nums.count(12)) # 괄호 안 값이 몇 개 있는지 확인
# 위치 찾기(탐색) - index
print(nums.index(12)) # 괄호 안 값의 인덱스 찾고 싶을때

# 순서 정렬 - sort(), sorted
nums = [30,10,20]
# nums.sort() # 역순 정렬은 sort(reverse = True) , reverse 기본값은 False
# 뒤집기 - reverse() 정렬이 아닌 단순히 앞뒤전환
nums.reverse()
print(nums)

