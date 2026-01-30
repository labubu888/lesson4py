print("enter marks obtainedd in 4 subjects: ")
maths = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
history = int(input("history :"))
sum = maths+english+science+history
print("sum of maths,english,science and history")
perc = (sum/400)*100
print(end="percentage mark = ")
print(perc)