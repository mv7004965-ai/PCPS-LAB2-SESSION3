# 4. Write a Python program to check whether a given number is Armstrong number or not

n = int(input("Enter a number: "))

if n < 0:
    print("Not an Armstrong number")
else:
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print("Armstrong number" if total == n else "Not an Armstrong number")