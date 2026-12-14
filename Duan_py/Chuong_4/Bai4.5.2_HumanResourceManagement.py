csdl = {
    '2026001' : {'ten' : 'Nguyễn Văn A', 'bo_phan' : 'CNC'},
    '2026002' : {'ten' : 'Trần Thị B', 'bo_phan' : 'QA'}
}


while True :
    print()
    print("======= Quản lý nhân sự ======")
    print("1. Hiển thị CSDL")
    print("2. Thêm CSDL")
    print("3. Sửa CSDL")
    print("4. Xóa CSDL")
    print("5. Thoát")
    chon = int(input("Choose option 1-5 : "))

    if chon == 1 :
        print(f'{'Mã GEN':<10} {'Họ và tên':<20} {'Bộ phận':10}')
        print('-'*40)
        for gen, info in csdl.items() :
            print(f'{gen:<10} {info['ten']:<20} {info['bo_phan']}')

    elif chon == 2 :
        them = input("Nhập mã GEN muốn thêm : ").strip()
        while not them :
            print("❌ Không được để trống! Vui lòng nhập lại")
            them = input("Nhập mã GEN muốn thêm : ").strip()

        if them in csdl.keys() :
            print(f"❌ Mã GEN {them} đã tồn tại!")
        else :
            ten = input("Họ và tên : ").strip()
            while not ten :
                print("❌ Không được để trống! Vui lòng nhập lại")
                ten = input("Họ và tên : ").strip()

            bp = input("Bộ phận : ").strip()
            while not bo_phan :
                print("❌ Không được để trống! Vui lòng nhập lại")
                bp = input("Bộ phận : ").strip()

            csdl[them] = {'ten' : ten, 'bo_phan' : bp}
            # csdl.setdefault(them, {'ten' : ten, 'bo_phan' : bo_phan})     // Hàm Setdefault không ghi đè trong trường hợp đã tồn tại
            print("✅ Dữ liệu đã được thêm thành công")

    elif chon == 3 :
        sua = input("Nhập mã GEN cần chỉnh sửa : ").strip()
        if sua not in csdl.keys() :
            print("❌ Mã GEN không có sẵn trong CSDL!")
        else :
            ten = input("Họ và tên : ")
            bo_phan = input("Bộ phận : ")
            print()

    elif chon == 4 :
        pass

    elif chon == 5 :
        print("Kết thúc chương trình")
        break

    else :
        print("Lựa chọn không hợp lệ ! Mời chọn lại")

