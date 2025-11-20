def fib(f):
    if f<=1:
        return f
    return fib(f-1)+fib(f-2)    
f=6
print(fib(f)) 