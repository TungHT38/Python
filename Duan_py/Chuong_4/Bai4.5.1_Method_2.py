so = ['không', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín', 'mười']

while True :
    n = int(input("Nhập số từ 0-99 : "))

    chuc = n // 10
    don_vi = n % 10

    if n <= 10 :
        print(f'{n} -> {so[n]}')
    elif n < 20 :
        if don_vi != 5 :
            print(f'{n} -> Mười {so[don_vi]}')
        else :
            print(f'{n} -> Mười lăm')
    elif don_vi == 0 :
        print(f'{n} -> {so[chuc]} mươi ')
    elif n >20 :
        if don_vi != 4 and don_vi != 5 and don_vi != 1 :
            print(f'{n} -> {so[chuc]} mươi {so[don_vi]}')
        elif don_vi == 4 :
            print(f'{n} -> {so[chuc]} mươi tư')
        elif don_vi == 5 :
            print(f'{n} -> {so[chuc]} mươi lăm')
        else :
            print(f'{n} -> {so[chuc]} mươi mốt')