print("Welcome to Number Game")
num = input('write "start" to start the game: ')
if num == "start":
    number = int(input("Enter the range of number you want to calculate: "))
    for i in range(1, number + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("TinPach")
        elif i % 3 == 0:
            print("Tin")
        elif i % 5 == 0:
            print("Pach")
        else:
            print(i)
else:
    print("wrong input try again")