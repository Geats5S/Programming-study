#Daily Robot

from datetime import datetime  # 导入 datetime

name = input("enter your name")


if name == "Gates":
    print("Welcome, Gates")
    problem = input("What's your problem?")

    if problem == "weather":
        print("cloudy")
    elif problem == "time":
        current_time = datetime.now()  # 获取当前时间
        print(current_time)  # 打印当前时间
    else:
        print("Sorry, I don't understand your problem.")  # 如果问题不是 weather 或 time

else:
    print("Sorry, you have not right to access to the Program")



