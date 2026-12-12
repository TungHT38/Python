# Nhập số 0-99 sang tiếng Việt
n = int(input("Nhập số từ 0-99 : "))
chuc = {
    0 : '',
    1 : 'Mười',
    2 : 'Hai mươi',
    3 : 'Ba mươi',
    4 : 'Bốn mươi',
    5 : 'Năm mươi',
    6 : 'Sáu mươi',
    7 : 'Bảy mươi',
    8 : 'Tám mươi',
    9 : 'Chín mươi'
}

don_vi = {
    0: '',
    1: 'mốt',
    2: 'hai',
    3: 'ba',
    4: 'tư',
    5: 'lăm',
    6: 'sáu',
    7: 'bảy',
    8: 'tám',
    9: 'chín'
}

a = n // 10
b = n % 10

while n != 14 and n != 4 and n !=1 and n != 0 and n != 11 and n != 5 :
    for i in don_vi.keys() :
        if b == i:
            for j in chuc.keys() :
                if a == j :
                    print(n, "->", chuc[j], don_vi[i])
                    break
else :
    if n == 14 :
        print(n, "-> Mười bốn ")
    elif n == 4 :
        print(n, "-> Bốn ")
    elif n == 1 :
        print(n, "-> Một")
    elif n == 0 :
        print(n, "-> Không")
    elif n == 11 :
        print(n, "-> Mười một")
    elif n == 5 :
        print(n, "-> Năm")
