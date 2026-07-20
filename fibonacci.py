#fibonacci
n=int(input("enter the range:"))
a=0
b=1
print(a,b)
for i in range(2,n):
    fib=a+b
    print(fib,end=" ")
    a=b
    b=fib
