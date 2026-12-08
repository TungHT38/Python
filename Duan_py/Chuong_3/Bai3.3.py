# for i in range(5) :
#     print(i, end="\n")

# Bài tập với vòng lặp for...else
# for a in range(1,4) :
#     print("Lần lặp thứ ", a)
#
# else :
#     print("Vòng lặp kết thúc bình thường")

# for i in range(10,21) :
#     print("Kiểm tra ", i)
#
#     if i % 7 == 0 :
#         print(i, "chia hết cho 7")
#         break
# else :
#     print("Dãy không có số nào chia hết cho 7")

# vòng lặp for với String, List
# for i in 'samsung' :
#     print(i, end=' ')

# diem = [8, 5, 9, 3, 7]
# tong = 0
# for a in diem :
#     tong += a
#
# print(tong)

# # Hàm for lồng nhau
# for i in range(1,10) :
#     for j in range(1,10) :
#         print(f'{j} * {i} = {i * j}', end = "\t")
#     print()

# Bài tập vận dụng tính tổng giai thừa
sum = 0
a = 1
b = int(input("Nhập giá trị giai thừa muốn tính tổng : "))
for i in range(1, b+1) :
    a *= i
    sum += a

print("Tổng cần tìm là : ", sum)


