#1. Write a python program to find the sum of digits of a given number

def sod(n):
    total=0
    while n>0:
        digit=n%10
        total+=digit
        n = n//10
    return total
print(sod(123))