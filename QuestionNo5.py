def check(No):
    if No%3== 0 and No%5==0:
        print("Divsible by 3 and 5")
    else:
        print("Not Divsible by 3 and 5")

num = int(input("Enter A number"))
check(num)