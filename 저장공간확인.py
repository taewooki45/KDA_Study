""" list = [1,2,3,4,5,6]
print(list)
print(id(list))

list[:] = []
print(list)
print(id(list))

print(id(list[:]))

a = 1
print(id(a))

숫자는 1~255 고정id 그이후부턴 메모리값다를건데

b = 1
print(id(b)) """

""" lotto = [1,2,3,4,5,6]
save = []
save.append(lotto)
print(save)
lotto[:] = []
print(save)

save = [[],[]]
print(save) """

save = []
lotto = []
data = save.copy()
def test():
    lotto[:] = [1,2,3,4,5,6]
    save[:] = lotto[:]
    saave = save.copy()
    print(saave)
    return saave
    
a =test()
print(a)