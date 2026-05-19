#测试
# 一个简单的猜数字小游戏

import random

print("=" * 40)
print("     欢迎来到猜数字游戏！")
print("=" * 40)
print("我已经想好了一个1到100之间的数字")
print("你有10次机会猜中它")
print("-" * 40)

# 随机生成1-100的数字
secret_number = random.randint(1, 100)
attempts = 10

for i in range(attempts):
    remaining = attempts - i
    print(f"\n还剩 {remaining} 次机会")

    try:
        guess = int(input("请输入你猜的数字: "))
    except ValueError:
        print("请输入有效的数字！")
        continue

    if guess < 1 or guess > 100:
        print("请在1-100之间猜数字！")
        continue

    if guess == secret_number:
        print(f"\n🎉 恭喜你！猜对了！答案就是 {secret_number}")
        break
    elif guess < secret_number:
        print("太小了，再大一点！")
    else:
        print("太大了，再小一点！")
else:
    print(f"\n😢 很遗憾，机会用完了！答案是 {secret_number}")

print("\n游戏结束，感谢你的参与！")