
import random
print("=====================================")
print("Welcome To random Math Quiz")
print("You will get five random questions")
qn = 1
score = 0
while qn <= 5:
    num1 = random.randint(1,20)
    num2 = random.randint(1,20)
    oper = ["+","-","*","/"]
    op = random.choice(oper)
    if op == "/":
        num1 = num1*num2
    if op == "+":
        correct = num1+num2
    elif op == "-":
        correct = num1 - num2
    elif op == "*":
        correct = num1 * num2
    else :
        correct = num1//num2



    print(f"Question {qn} ")
    print(f"what is {num1}{op}{num2}")
    ans = int(input("Enter your answer: "))
    if ans == correct:
        print("Correct answer!")
        score = score+1
    else:
        print("Incorrect answer")
        print(f"The correct answer is {correct}")
    qn = qn+1

print(f"Your Total score is {score}/{qn-1}")
print("Thanks for playing!! ")
print("=========================================")

