num = int(input("Enter a number: "))

if num <= 1:
    print("Not prime")
else:
    # بررسی بخش‌پذیری از ۲ تا n-1
    for i in range(2, num):
        if num % i == 0:
            print("Not prime")
            break
    else:
        # اگر حلقه بدون break تمام شود، عدد اول است
        print("Prime")