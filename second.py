
# 1. W.A.P. TO PRINT TABLE OF ANY NUMBER TILL 10

n = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(n, "*", i, "=", n*i)
    i = i + 1


# 2. W.A.P. TO PRINT SUM OF NUMBERS FROM 1 TO 10

c = 0
i = 1

while i <= 10:
    c = c + i
    i = i + 1

print("Sum =", c)


# 3. W.A.P. TO PRINT ALL EVEN NUMBERS BETWEEN 1 TO 10

i = 1

while i <= 10:
    if i % 2 == 0:
        print(i)
    i = i + 1


# 4. W.A.P. TO COUNT DIGITS IN A GIVEN NUMBER

n = int(input("Enter any number: "))
n = abs(n)
c = 0

if n == 0:
    c = 1
else:
    while n > 0:
        c = c + 1
        n = n // 10

print("Total digits =", c)


# 5. W.A.P. TO PRINT VOWELS FROM A GIVEN STRING

s = "cybrom"

for i in s:
    if i in "aeiou":
        print(i)


# 6. W.A.P. TO PRINT OVERALL PERCENTAGE AND GRADE
# FOR AN INDIVIDUAL STUDENT

p = int(input("Enter Physics marks: "))
c = int(input("Enter Chemistry marks: "))
m = int(input("Enter Maths marks: "))

if 0 <= p <= 100 and 0 <= c <= 100 and 0 <= m <= 100:

    total = p + c + m
    percentage = (total / 300) * 100

    if percentage >= 80:
        result = "DIST."
    elif percentage >= 60:
        result = "1st Division"
    elif percentage >= 50:
        result = "2nd Division"
    elif percentage >= 35:
        result = "3rd Division"
    else:
        result = "Fail"

    print("Total Marks =", total, "/ 300")
    print("Percentage =", round(percentage, 2), "%")
    print("Grade =", result)

else:
    print("Invalid marks entered")

