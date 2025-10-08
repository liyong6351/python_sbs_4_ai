# 概览

本文档记录的是Basic相关的日志

## 1.Python的安装

- Python的安装
    - 下载python最新版
- IDE的安装
    - visual Studio Code 的安装
    - PyCharm的安装

## 2.import相关

- import 与 from...import
    - 在 Python 用 import 或者 from...import 来导入相应的模块。
    - 将整个模块 (somemodule) 导入，格式为：import somemodule
    - 从某个模块中导入某个函数,格式为： from somemodule import somefunction
    - 从某个模块中导入多个函数,格式为： from somemodule import firstfunc, secondfunc, thirdfunc
    - 将某个模块中的全部函数导入，格式为： from somemodule import *

## 4.数据类型

Python的标准数据类型有：

1. Number 数值类型
2. String 字符串
3. List 列表
4. Tuple 元组
5. Dictionary 字典
6. Set 集合
7. Boolean 布尔
8. None

按照Python3的六个标准数据类型中:
- 不可变数据(3个): Number, String, Tuple
- 可变数据(5个): List, Set, Dictionary, Bytearray, Memoryview

### 4.1 Number

Python 3 支持 int（整型）、float（浮点型）、bool（布尔型）、complex（复数）

### 4.2 String 字符串

- Python 中的字符串 str 用单引号(' ')或双引号 (" ") 括起来，同时使用反斜杠 (\) 转义特殊字符。
- 如果你不想让反斜杠发生转义，可以在字符串前面添加一个 r，表示原始字符串，也可以使用repr()函数表示