# s = {1, 2, 3, 4, 5, 6, 6, 5, 3}
#
# print(s)
# print(len(s))
#
# # Khai báo set rỗng
# empty_s = set()
# print(empty_s)
# print(type(empty_s))
#
# print()
# print("Thêm/xóa phần tử")
#
# s.add(7)            # Chỉ thêm 1 phần tử
# s.update([4,5,6,8])
# s.update(({8,9}))
# s.remove(1)         # Báo lỗi nếu không tồn tại
# s.discard(2)        # Cũng xóa nhưng không báo lỗi
# print(s)
# print(len(s))
#
# s.clear()
# print(s)

# Phép toán trong Set
a = {'a','b','c','d','e'}
b = {'d','e','f','g','h'}

print(a - b)
print(a ^ b)
print(a & b)
print(a | b)

# Ứng dụng - Loại bỏ phần tử trùng nhau trong mảng
lst = ['a','b','a','d','b']
unique = list(set(lst))
print(unique)

# Tìm phần ử chung của 2 mảng
lst2 = ['a','b','c','d','e']
common = list(set(lst) & set(lst2))
print(common)