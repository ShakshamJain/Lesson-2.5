num = int(input("Enter a number: "))

if num%20 == 0:
    print("Twist")
elif num%15 == 0:
    pass
elif num%5 == 0:
    print("Fuzz")
elif num%3 == 0:
    print("Buzz")
else:
    print(num)