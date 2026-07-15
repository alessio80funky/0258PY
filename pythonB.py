#演算子
#基本的にはJavaScriptと同じ演算子を使います
#算術演算子

a = 3
b = 2

print(a+b)#5
print(a-b)#1
print(a*b)#6
print(a/b)#1.5
print(a//b)#1　＜＜こちらだけ違う
print(a%b)#1
print(a**b)#9


#リスト

fruits = ["りんご","バナナ","みかん"]

print(fruits[0])
print(fruits[1])


fruits.append("ぶどう")

fruits[1]="メロン"


print(fruits)#['りんご', 'メロン', 'みかん', 'ぶどう']

print(fruits[1],fruits[2])# メロン みかん
print(fruits[3])#ぶどう



#タプル
colors=("赤","青","黄")

print(colors)
print(colors[1])

#colors[0]="緑" <<<エラー


#辞書型

student = {"name":"佐藤","age":20, "score":85}

print(student)#{'name': '佐藤', 'age': 20, 'score': 85}
print(student["name"])#佐藤

student["name"]="Alessio"
print(student["name"])#Alessio
print(student)#{'name': 'Alessio', 'age': 20, 'score': 85}

#if文

score = 85

if score >=80:
    print("合格")
else:
    print("不合格")




#比較演算子と論理演算子

age = 20

score = 20

print(age>=18)#True

print(score>=80)#False

if age >= 18 and score >= 70:
    print("Test")

if age < 18 or score < 70:
    print("Test")


#for文

fruits = ["りんご","バナナ","みかん"]

for i in fruits:
    print(i)


#while
count = 0

while count < 5:
    print(count)
    count = count + 1 #[++] javascriptと違ってインクリメント演算子がないです

#elif

score = 78

if score >= 90:
    print("A")
elif score >= 60:
    print("B")
elif score >= 40:
    print("C")
else:
    print("D")