#変数

name = "佐藤"
age = 20

print(name)
print(age)

#テンプレート文字列
print(f"{name}は{age}才です")

#関数

def say_hello():
    print("hello")

say_hello()

#戻り値・引数

a = 2
b = 1

def add(a,b):
    return a + b
num = add(a,b)

print(num)


name = "田中"

def greet(name):
    return f"{name}さん、こんにちは"

print(greet(name))

#データ型

name = "Alessio"#文字列型
age = 18 #整数型
height = 181.5 #少数型
is_Teacher = True #頭文字が大文字　真偽値型

print(type(name))
print(type(age))
print(type(height))
print(type(is_Teacher))


age = 20

print(age + 5)

print(f"私は{age}才です")


#print("私は" + {age} + "才です") ->>　エラー


#str型

msg = "hello python"

print(msg)
print(msg.upper())
print(msg.replace("python", "world"))

#int型・float型

import math

score = 85
count = 3
height = 181.5
average = 82.5

print(score + 10)
print(height)
print(math.floor(score / count))#28.333333333333332
print(type(score / count))

#bool型

is_Teacher = True
is_Adult = False

age = 18


print(is_Teacher)#True
print(is_Adult)#False
print(age >= 18)#True
print(age < 18)#False

