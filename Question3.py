# Using recursion, print numbers from 1 to N.
def num(n):
    if n==0:
        return
    num(n-1)
    print(n)
n=int(input())
num(n)
print()