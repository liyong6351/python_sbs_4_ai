# Fibonacci series: 斐波那契数列
# 两个元素的总和确定了下一个数

a, b = 0, 1

while a < 100:
    print(b, end=",")
    a, b = b, a + b

age = int(input("请输入您家狗狗的年龄:"))

print("==")

if age < 0:
    print("请输入正确的年龄")
elif age == 1:
    print("相当于14岁的人类")
elif age == 2:
    print("相当于22岁的人类")
elif age > 2:
    human = 22 + (age - 2) * 5
    print("对应人类的年龄:", human)

input('点击 enter 键退出')
