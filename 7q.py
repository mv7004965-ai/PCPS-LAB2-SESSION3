# 7. Write a python program to generate the Fibonacci series up to n terms using loop

n = int(input("Enter the number of terms: "))
a, b = 0, 1
for i in range(n):
    print(a, end=' ')
    a, b = b, a + b
print()