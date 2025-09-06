number = int(input("Please choose a number:"))

if number > 1:
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            print(str(number) + " is not a prime number")
            break
    else:
        print(str(number) + " is a prime number")
else:
    print(str(number) + " is not a prime number")