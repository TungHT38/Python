# school = {
#     'office' : {'room1' : 'Finance', 'room2' : 'Logistics'},
#     'lab' : {'lab1' : 'Physics', 'lab2' : 'Chemistry'}
# }
#
# print(school)
# print(type(school))
# print(school['office']['room1'])
# print(school['office'])
# print(school.values())

# d = {
#     "một" : 1,
#     "hai" : 2,
#     'bai' : 3
# }
#
# print(d)
# print(type(d))
# print()
#
# # Cách 2
#
# car = dict(
#     brand = "Honda",
#     year = "2026"
# )
#
# print(car)
# print(type(car))
# print(car.keys())
# print(car['brand'])
# print(car.get('years', 'no exist'))

# d = {
#     'a' : 1,
#     'b' : 2,
#     'c' : 3
# }
#
# d['d'] = 4
# d['a'] = 5
# del d['b']
# print(d)
#
# print(d.keys(), type(d.keys()))
# for key in d :
#     print(key, ":", d[key])
#
#
# print(d, type(d))
# for i in d.values() :
#     print(i, end=" ")
#     print()
#
# print(d.values(), type(d.values()))
# for i, x in d.items() :
#     print(i, x)
#
# d2 = {
#     'd' : 200,
#     'e' : 100
# }
#
# d.update(d2)
# print(d)
#
# removed = d.pop('e')
# print(removed)
# print(d)
# print()
#
# last_item = d.popitem()
# print(last_item)
# print(d)
#
# d.setdefault('c', 100)
# print(d)
# d.setdefault('d', 100)
# print(d)
#
# # Kiểm tra tồn tại
# print('e' in d)
# c = d.copy()
# # c.clear()
# print(c)

# Dùng làm key _ Ứng dụng thực tế
students = ['Hana', 'Nick', 'Stephen', 'john']
d3 = dict.fromkeys(students, False)
print(d3)

d3['Nick'] = True
print(d3)
print(type(d3))

# t = (1, 2, 3)
# a,b,c = t
# print(a)
# print(b)
# print(c)