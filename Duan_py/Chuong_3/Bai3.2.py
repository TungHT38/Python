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

# Bài toán đánh giá điểm
diemm = float(input("Nhập điểm trên thang điểm 10 : "))

if diemm > 10 :
    print(diemm, "không nằm trong thang chấm điểm")
elif diemm > 9 :
    print("xuất sắc")
elif diemm > 8 :
    print("Giỏi")
elif diemm > 6.5 :
    print("Khá")
elif diemm > 5 :
    print("Trung bình")
else :
    print("Yếu")