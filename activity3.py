num = int(input("Enter a number: "))

for i in range(num, -1, -1):
    if i==5:
        continue
    print(i)