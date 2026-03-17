a, b = map(int, input().split())
f1 = 0
f2 = 1
found = False
while f1 <= b:
    if f1 >= a:
        print(f1, end=" ")
        found = True
    f1, f2 = f2, f1 + f2
if not found:
    print("В заданном диапазоне нет чисел Фибоначчи")