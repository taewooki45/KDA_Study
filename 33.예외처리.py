""" try:
# 오류가 발생할 수 있는 코드
except 오류종류:
# 오류가 발생했을 때 실행 """

try:
    x =int(input("숫자 입력: "))
    result = 10 / x
except ValueError:
	print("숫자를 입력해야 합니다.")
except ZeroDivisionError:
	print("0으로 나눌 수 없습니다.")
 
try:
    age =int(input("나이 입력: "))
except ValueError:
	print("숫자를 입력하세요.")
#성공했을 때만
else:
	print("입력 성공:", age)
 
try:
    age =int(input("나이 입력: "))
except ValueError:
		print("오류 발생")
#항상 실행되는 블록
finally:
		print("프로그램 종료")