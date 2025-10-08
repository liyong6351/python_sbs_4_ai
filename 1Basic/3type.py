x = "Hello"
print(type(x))
x = 100
print(type(x))
x = (1, 2, 3)
print(type(x))
x = [1, 2, 3]
print(type(x))

str = "W3Cschool"
print(str)
print(str[0:-1])
print(str[0])
print(str[2:5])
print(str[2:5:2])
print(str * 3)
print(str + '你好')

print('--------------------------------------')

print(str + "\n" + str)
print(str + r"\n" + str)

'''
空行: 建议在函数之间使用两行空行，有利于重构和可读性
'''

'''
等待用户输入: input函数
'''

x = input("请输入一个信息:")
print(type(x))

x = int(input("请输入其他数据"))
if (x > 0) :
    print("大于零")
elif (x < 0) :
    print("小于零")
else :
    print("等于零")


print("不换行",end="")
print(x)

'''
import 与 from...import
在 Python 用 import 或者 from...import 来导入相应的模块。
将整个模块 (somemodule) 导入，格式为：​ import somemodule
从某个模块中导入某个函数,格式为：​ from somemodule import somefunction
从某个模块中导入多个函数,格式为：​ from somemodule import firstfunc, secondfunc, thirdfunc
将某个模块中的全部函数导入，格式为：​ from somemodule import *
'''