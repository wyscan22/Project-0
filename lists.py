_list = []
for i in range(100):
    _list.append(i + 1)

for i in range (100, 0, -1):
    if i % 3 == 0 and i % 2 == 1:
        _list.remove(i)

print(_list)