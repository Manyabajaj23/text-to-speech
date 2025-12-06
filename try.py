# x=10
# y=0
# print(x/y)
# print("password")
try:
    x=10
    y=2
    print(x/y)
except ZeroDivisionError:
    print("you cant divide a number by 0")
finally:
    print("password")