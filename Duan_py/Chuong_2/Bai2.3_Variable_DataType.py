a = 42
b = -7
c = 0

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))

# số thực
d = 3.14
e = -0.5
f = int(e)

print(d)
print(e)
print(f)

print(type(d))
print(type(e))

from fractions import Fraction
a = Fraction('0.3')
b = Fraction(3, 4)
print(a)
print(b)
print(type(a))
print(type(b))

x = True
print(type(x))

# Falsy value
print(bool(0))
print(bool(""))
print(bool([]))
print(bool(None))
print(bool({}))

# Truthy value
print(bool(1))
print(bool("abc"))

# ép kiểu
my_number = 105.5456
so_nguyen = int(my_number)
print(so_nguyen)

lam_tron = round(my_number, 2)
print(lam_tron)