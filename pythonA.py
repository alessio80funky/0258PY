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


n = "田中"

def greet(n):
    return f"{n}さん、こんにちは"

print(greet(n))