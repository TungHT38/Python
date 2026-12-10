## Chương trình thực hành vòng lặp While
# hoi_thoat = ""
#
# while hoi_thoat != "y" :
#     print("Chương trình đang chạy ... ")
#     hoi_thoat = input("Nhập y để thoát : ")
#
# print("Chương trình kết thúc")

# # Bài tập tam giác ngược
# i = int(input("Nhập i : "))
#
# while i > 0 :
#     print(i*"*")
#     i -= 1

#Bài tập tính tổng các số chia hết cho 5 từ 10-100
sum = 0
i = 10
while i <= 100 :
    if i % 5 == 0 :
        sum += i
    i += 1

print("Tổng cần tìm là :", sum)