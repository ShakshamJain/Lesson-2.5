a = input("Enter a message: ").upper()

for i in a:
    if i=="A":
        print("A is found.")
        break
    else:
        print("The letter A is not in the text.")