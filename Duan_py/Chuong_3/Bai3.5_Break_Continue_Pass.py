for i in range(1, 11) :
    if i == 5 :
        print("Gặp 5 thì dừng lại")
        break
    print(i, end =" ")

for i in range(1, 11) :
    if i % 2 == 0 :
        continue
    print(i, end = " ")
print()

for i in range(1, 11) :
    if i % 2 == 0 :
        pass
    else :
        print(i, end=" ")

for i in range(10) :
    pass