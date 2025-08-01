num1 = float(input("Enter your English marks :"))
num2 = float(input("Enter your Hindi marks :"))
num3 = float(input("Enter your Scince marks :"))
num4 = float(input("Enter your Account marks :"))
num5 = float(input("Enter your Economic marks :"))
total = (num1 + num2 + num3 + num4 + num5)

average =  total / 5
print("Total",total)
print("Average :",average)


if num1 < 20 or num2 < 20 or num3 < 20 or num4 < 20 or num5 < 20:
    print("All Over Fail")
elif average >= 90:
    print("Grade : A+")
elif average >= 80:
    print("Grade :A")
elif average >= 70:
    print("Grade : B")
elif average >= 60:
    print("Grade : C")
elif average >= 50:
    print("Grade : D")
else :
    print("Fail")