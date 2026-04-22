name=input("enter your name : ")
age=int(input("enter your age : "))
hobby=input("enter your hobby : ")
if age<18:
    category="Teen"
elif age<60:
    category="Adult"
else:
    category="senior "
print("hello ", name)
print("your age",age)
print("your hobby",hobby)