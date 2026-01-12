# 셋  set
# 생성 / 출력 (중복 제거 + 순서 없음)
s = {10,20,20,30}
print(s)
s.add(40) # 값 추가 
s.update([10,20,30,50]) # 여러개 값 추가
print(s)
# 값 삭제1
# s.remove(99)  에러 없는값을 삭제 불가능
s.remove(30)
print(s)
# 값 삭제2 - discard()
s.discard(99) # 값이 없으면 따로 에러는 안뜨고 무시
# 값 삭제3 - pop() 임의 값 삭제 후 반환
x = s.pop()
print(x)
print(s)
# 전체 삭제 - clear()
#s.clear()

names = ['민수', ' 철수', '민수', '영희']
uniqe = set(names)
print(uniqe)

a = list((10,20,30))
print(a)
print(type(a))
# 집합 연산
a = {1,2,3}
b = {3,4,5}
print(a | b) # 합집합 or 
print(a & b) # 교집합  and
print(a - b) # 차집합 not
print(a ^ b) # 대칭차집합 xor 교집합 날리기 

# 비트 연산자와 논리 연산자 
print('' or 'a')    # 앞이 False면 뒤를 선택 
print('a' or 'aa')  # 앞이 True면 앞을 선택
print(0 and 999)    # 앞이 Fasle면 앞을 반환
print(10 and 999)   # 앞이 True 면 뒤를 반환 

# 좌석 배치 변경 전과 후
before = {('A',1),('A',2),('B',1)}
after = {('A',1),('B',2),('B',1)}

print('공통 좌석 :', before & after)
print('사라진 좌석 :', before - after)
print('추가된 좌석 :', after - before)
print('변경된 좌석 :', before ^ after)