# 튜플
# ()
t = (10,20,30) # tuple
print(t)

t2 = 10,20,30
print(type(t2))

t3 = (10,) # 1개일 땐 무조건 괄호 및 컴마
print(t[0], t[1], t[2])

# 튜플은 불변 자료형

for x in t:
    print(x)
    
# 슬라이싱
print(t[1:])
# count()
print(t.count(20))
# index()
print(t.index(20))

t = 10,20,30
a,b,c = t
print(a,b,c)

x, y = 1,2
x, y = y, x
print (x,y)