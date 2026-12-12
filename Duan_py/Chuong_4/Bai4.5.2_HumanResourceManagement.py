csdl = {
    '2026001' : {'ten' : 'Nguyễn Văn A', 'bo_phan' : 'CNC'},
    '2026002' : {'ten' : 'Trần Thị B', 'bo_phan' : 'QA'}
}


while True :
    print("1. Hiển thị CSDL", end='\t')
    print("2. Thêm CSDL", end='\t')
    print("3. Sửa CSDL", end='\t')
    print("4. Xóa CSDL", end='\t')
    print("5. Thoát", end='\n')
    option = int(input("Choose option 1-5 : "))

    if option == 1 :
        for i in csdl.values() :
            print(i)

    if option == 2 :
        add = input("Nhập mã GEN muốn thêm mới : ")
        for i in csdl.keys() :
            if add == i :
                print("Mã Gen đã tồn tại")
                break
            else :
                pass

    if option == 3 :
        edit = input("Nhập mã Gen cần chỉnh sửa : ")
        for i in csdl.keys() :
            if edit == i :
                a = input("Họ và tên : ")
                b = input("Bộ phận  : ")
                csdl.setdefault(i, {'ten' : a, 'bo_phan' : b})

            else :
                print("Mã GEN không tồn tại")
                break

    if option == 4 :
        delete = input("Nhập mã Gen muốn xóa : ")
        for i,x in csdl.items():
            if delete == i:
                a = csdl[delete]['ten']
                b = csdl[delete]['bo_phan']
                c = csdl.pop(delete)
                print(f"Đã xóa nhân viên : {a} ở bộ phận {b}")

            else:
                print("Mã GEN không tồn tại")
                break

    elif option == 5 :
        break
