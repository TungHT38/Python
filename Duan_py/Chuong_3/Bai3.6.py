# # Bài tập tìm số hoàn thiện từ 1-1000
# count = 0
# for i in range(1, 1001) :
#     a = 0
#     for j in range(1, i) :
#         if i % j == 0 :
#             a += j
#     if a == i :
#         print(i, end=" ")
#         count +=1
#
# print("Số lượng số hoàn thiện từ 1-1000 là : ", count)
from operator import truediv

# #Bài tập kiểm tra năm nhuận
# nam = int(input("Nhập năm cần kiểm tra : "))
#
# if ( nam % 4 ==0 and nam % 100 != 0 ) or nam % 400 == 0 :
#     print(nam, "là năm nhuận")
# else :
#     print(nam, "là năm không nhuận")
#
# print("Năm nhuận từ 2000-2100 : ")
# for i in range(2000, 2101) :
#     if (i % 4 == 0 and i % 100 != 0) or i % 400 == 0:
#         print(i, end=" ")


# # Bài tập tìm tất cả số nguyên tố dưới 100 và tính tổng của chúng
# sum = 0
# for i in range(2, 100) :
#     count = 0
#     for j in range(1, i + 1) :
#         if i % j == 0 :
#             count +=1
#     if count == 2 :
#         print(i, end=" ")
#         sum += i
# print()
# print("Tổng các số nguyên tố dưới 100 là :", sum)

# Bài tập tìm tất cả số nguyên tố dưới 100 và tính tổng của chúng (cách 2)
sum = 0
for i in range(2, 100) :
    la_nguyen_to = True
    for j in range(2, i) :
        if i % j == 0 :
            la_nguyen_to = False
            break
    if la_nguyen_to == True :
        print(i, end = " ")
        sum += i
print()
print(sum)

