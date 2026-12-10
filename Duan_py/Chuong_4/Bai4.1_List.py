# # List
# x = [0, 1, 2, 3, 4, 5, 'Hello', True, [1, 2]]
# numbers = [0,1,2,3,4]
# rong = []
# char = ['c', 'f', 'd','r','p']
# numbers[1] = -1
# del numbers[2:4]
# numbers.remove(4)
# numbers.append(5)
# numbers.insert(3, 6)
# numbers.extend([7,8,9])
# numbers.sort()
# numbers.reverse()
# numbers.pop(0)
# char.sort()
# char.reverse()
# # char.clear()
#
# print(numbers.pop(0))
# print(x)
# print(x[6])
# print(x[-1])
# print(x[4:9:2])
# print(x[:4])
# print(x[::-1])
# print(numbers)
# print(char)
#
# for i in x :
#     print(i, end=' ')
# print()
#
# # Khác
# print(max(char))
# print(len(char))
# print(min(numbers))
# print(x.count(1))
#
# # index tìm vị trí, trả về vị trí index đầu tiên xuất hiện trong list, nếu không tìm thấy thì chương trình báo lỗi
# print(x.index('Hello'))
#
# copy = x.copy()
# print(copy)
#
# copy.clear()
# print(copy)
# print(x)
#
# print(x + numbers)
# print([1, 2] * 3)
# print('Hello' in x)

# Bài tập nhập số nguyên n, tạo 1 list có n phần tử, mỗi phần tử là 1 số ngẫu nhiên từ 1-100
import random

# n = int(input("Nhập n : "))
# list = []
# for i in range(1, n + 1) :
#     list.append(random.randint(1, 100))
#
# print(list)

# # Bài tập nhập vào 1 danh sách số nguyên, sau đó tạo list mới chứa bình phương của từng phần tử vàdđếm số phần tử > 50
# a = []
# new_list = []
# count = 0
# n = int(input("Nhập số phần tử của danh sách : "))
# for i in range(n) :
#         a.append(int(input(f'Nhập phần tử thứ {i} : ')))
#
# # Tạo 1 list mới chứa bình phương từng phần tử của list cũ
# for i in range(len(a)) :
#     new_list.append(a[i] * a[i])
#
# # Đếm số phần tử lớn hơn 50
# for i in range(len(a)) :
#     if a[i] > 50 :
#         count += 1
#
# print(new_list)
# print("Số phần tử lớn hơn 50 là :", count)

# # Nhập 1 list các số nguyên, in ra có bao nhiêu số nhỏ hơn 5, in ra vị trí index của các số đó
# n= int(input("Nhập số lượng phần tử của danh sách : "))
# a = []
# for i in range(n) :
#     a.append(int(input(f'Nhập phân tử thứ {i} : ')))
#
# for i in range(len(a)) :
#     b = True
#     if a[i] < 5 :
#         print(a[i], end = ' ')
#         print("index", i)
#         b = False
# if b :
#     print("Không có số nào nhỏ hơn 5 trong danh sách")

# # Bài tập : Nhập 1 list số nguyên, tách thành 2 list riếng 1 chẵn 1 lẻ
# n = int(input("Nhập số lương phần tử trong danh sách : "))
# a = []
# b = []
# c = []
# for i in range(n) :
#     a.append(int(input(f'Nhập phần tử thứ {i} : ')))
#
# for i in range(n) :
#     if a[i] % 2 == 0 :
#         b.append(a[i])
#     else :
#         c.append(a[i])
#
# print(a)
# print("List chẵn :", b)
# print("List lẻ :", c)

n = int(input("Nhập n : "))
lst = []

for i in range(n) :
    x = int(input("nhập phần tử : "))
    lst.append(x)

chan = [] ; le = []
for i in lst :
    if i % 2 == 0 :
        chan.append(i)
    else :
        le.append(i)

print(lst)
print(chan)
print(le)