# Nhập số 0-99 sang tiếng Việt
n = int(input("Nhập số từ 0-99: "))

chuc = {
    0: '',
    1: 'Mười',
    2: 'Hai mươi',
    3: 'Ba mươi',
    4: 'Bốn mươi',
    5: 'Năm mươi',
    6: 'Sáu mươi',
    7: 'Bảy mươi',
    8: 'Tám mươi',
    9: 'Chín mươi'
}

don_vi = {
    0: 'không',
    1: 'một',
    2: 'hai',
    3: 'ba',
    4: 'bốn',
    5: 'năm',
    6: 'sáu',
    7: 'bảy',
    8: 'tám',
    9: 'chín'
}

a = n // 10
b = n % 10

if n < 0 or n > 99:
    print("Số không hợp lệ!")

elif n < 10:
    print(n, "->", don_vi[b].capitalize())

elif b == 0:
    print(n, "->", chuc[a])

elif b == 1 and a >= 2:
    print(n, "->", chuc[a], "mốt")

elif b == 4 and a >= 2:
    print(n, "->", chuc[a], "tư")

elif b == 5:
    print(n, "->", chuc[a], "lăm")

else:
    print(n, "->", chuc[a], don_vi[b])