name=input("What is your name?")
score1=int(input("What is the first score?"))
score2=int(input("What is the second score?"))
score3=int(input("What is the third score?"))
score4=int(input("What is the forth score?"))
score5=int(input("What is the fifth score?"))
average=(score1+score2+score3+score4+score5)//5
print("Your average score is",average)
if average >90:
    print("You got A")
elif average>80:
    print("You got B")
elif average>70:
    print("You got C")
elif average>60:
    print("You got D")
elif average>50:
    print("You got E")
else:
    print("You got F")
