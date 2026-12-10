# # Bài toán nhập điểm
# diem = float(input("Nhập điểm : "))
#
# if diem >= 8:
#     print('Chúc mừng ! Bạn đã được thưởng')

# # Bài toán nhập nhit độ cơ thể
# nhiet_do = float(input("Nhập nhiệt độ cơ thể : "))
#
# if nhiet_do > 37.5 :
#     print("Cảnh báo ! Bạn đang bị sốt")

# # Bài toán kiểm tra chẵn lẻ
# n = int(input("Nhập 1 số nguyên : "))
#
# if n % 2 == 0 :
#     print(n, "là số chẵn")
# else :
#     print(n, "là số lẻ")

# # Bài toán nhập tuổi người dùng
# tuoi = int(input("Nhập tuổi người dùng : "))
#
# if tuoi >= 18 :
#     print("Đủ tuổi lái xe")
# else :
#     print("Chưa đủ tuổi lái xe")

# # Bài toán đánh giá điểm
# diemm = float(input("Nhập điểm trên thang điểm 10 : "))
#
# if diemm > 10 :
#     print(diemm, "không nằm trong thang chấm điểm")
# elif diemm > 9 :
#     print("xuất sắc")
# elif diemm > 8 :
#     print("Giỏi")
# elif diemm > 6.5 :
#     print("Khá")
# elif diemm > 5 :
#     print("Trung bình")
# else :
#     print("Yếu")

# # Bài tập phân loại kích thước sản phẩm
# kich_thuoc = float(input("Nhập kích thước sản phầm (mm) : "))
#
# if kich_thuoc >= 100 :
#     print("Loại A - Lớn")
# elif kich_thuoc >=50 :
#     print("Loại B - Vừa")
# elif kich_thuoc >=20 :
#     print("Loại C - Nhỏ")
# else :
#     print("NG - Quá nhỏ")

# Bài tập tính chỉ số BMI
chieu_cao = float(input("Nhập chiều cao (m) : "))
can_nang = float(input("Nhập cân nặng (kg) : "))
BMI = can_nang / (chieu_cao*chieu_cao)

if BMI < 15 :
    print("Quá gầy")
elif 15 <= BMI <= 16 :
    print("Gầy")
elif 16 <= BMI <= 18.5 :
    print("Hơi gầy")
elif 18.5 <=BMI <= 25 :
    print("Bình thường")
elif 25 <= BMI <= 30 :
    print("Hơi béo")
elif 30 <= BMI <= 35 :
    print("Béo")
else :
    print("Quá béo")