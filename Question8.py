# Using recursion, check whether a string is a palindrome or not.
def pal(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return pal(s[1:-1])
s = "madam"
if pal(s):
    print("Palindrome")
else:
    print("Not Palindrome")