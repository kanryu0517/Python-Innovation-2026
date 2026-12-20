# age=12
# message="私は"+str(age)+"歳です"
# print(message)

# age=100

# if age>=20:
#     print("成人です")
# elif age>=6 and age<20:
#     print("未成年です")
# else:
#     print("幼児です")


# score=93
# if score>=90:
#     print("S🏆")
# elif score>=70 and score<90:
#     print("A⭐")
# elif score>=50 and score<70:
#     print("B⭐")
# else:
#     print("C📚")

# for i in range(1,101):
#     for j in range(1,100):
#         i+=j
# print(i)

count=1
for count in range(1,101):
    if count%3==0 and count%5==0:
        print("FizzBuzz")
    elif count%5==0:
        print("Buzz")
    elif count%3==0:
        print("Fizz")
    else:
        print(count)