print("Enter marks obtained in 4 subjects:  ")
math= int(input("maths: "))
english= int(input("english: "))
spanish = int(input("spanish: "))
history = int(input("history: "))

sum = math+english+spanish+history
print("The sum of math, english, spanish and history is",sum,)

percentage = (sum/400)*100 

print(end = "Percentage Mark")
print(percentage)