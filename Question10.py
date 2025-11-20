# Write a recursive function to count the digits in a number.
def count(n):
    if n == 0:
        return 0
    return 1 + count(n // 10)
n = 12345
print(count(n))