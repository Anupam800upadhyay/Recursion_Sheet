# Using recursion, print numbers from N to 1.
def rev(r):
    if r==0:
        return
    print(r)
    rev(r-1)
r=int(input())
rev(r)
print( )