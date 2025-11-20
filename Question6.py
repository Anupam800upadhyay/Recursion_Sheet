# Find the sum of the digits of a given number using recursion.
def sum(n):
    if n==0:
        return 0
    return (n%10)+sum(n//10)
n=1234
print(sum(n))