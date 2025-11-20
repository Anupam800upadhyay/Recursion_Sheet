# Write a recursive function to reverse a string.
def reverse(s):
    if len(s) == 0:
        return s
    return s[-1] + reverse(s[:-1])
s = "hello"
print(reverse(s))