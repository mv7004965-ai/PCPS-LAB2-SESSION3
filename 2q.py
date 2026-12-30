# 2.Write a Pyhton program to reverse a given number

n = int(input("Enter a number: "))
sign = -1 if n < 0 else 1
num = abs(n)
rev = 0

while num > 0:
    rev = rev * 10 + num % 10
    num //= 10 
print("Reversed number:", sign * rev)