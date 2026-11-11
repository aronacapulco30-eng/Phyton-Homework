print("Enter Marks obtained in 5 Subjects:")

markOne = int(input())
markTwo = int(input())
markThree = int(input())
markFour = int(input())
markFive = int(input())

tot = markOne + markTwo + markThree + markFour + markFive
avg = (tot/5)

validRange = (0,101)

if avg not in validRange: 
    print("Not Avaliable")

elif avg in range(91,101):
    print("You're in A1")

elif avg in range(81,91):
    print("You are in A2")

elif avg in range(71,81):
    print("You are in B1")

elif avg in range(61,71):
    print("You are in B2")

elif avg in range(61,71):
    print("You are in C1")

elif avg in range(51,61):
    print("You are in C2")

elif avg in range(41,51):
    print("You are in D1")

elif avg in range(31,41,):
    print("You are in D2")

else:
    print("You got F")