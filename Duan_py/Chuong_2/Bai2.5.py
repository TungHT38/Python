from math import pi

# Khai báo hằng số
DO_SOI = 100
DO_DONG = 0

nhiet_do = 37

# Gán các giá tị trên 1 dòng
x = y = z = 0
a, b, c = 1, 2, 3

print(x,y,z)
print(a,b,c)
print(nhiet_do)
print(DO_SOI)
print(DO_DONG)

# Hoán đổi biên không cần biến tạm
a, b = b, a
print(a,b,c)

#Dùng hàm type() để kiểm tra kiểu
print(pi)
print(type(pi))

# Bai tập tìm 2 số khi biết tổng và hiệu
sum1 = float(input("Nhập tổng a + b : "))
sub1 = float(input("Nhập hiệu a - b : "))

a = (sum1 + sub1) / 2
b = (sum1 - sub1) / 2

print(f' Số lớn : {a} - Số bé : {b}')

# Bài tập 2 : Tìm 2 số khi biết tổng và tỉ số4
sum2 = float(input("Nhập tổng c + d : "))
div2 = float(input("Nhập tỉ số c / d : "))

d = sum2 / (div2 + 1 )
c = sum2 - d
print("Số cần tìm là : ", c, d)