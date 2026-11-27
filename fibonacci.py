def fibo(n):
    n1=0
    n2=1
    nexn=n2
    c=2
    print(n1," ",n2,end=" ")
    while c<n:
        print(nexn,end=" ")
        c+=1
        n1,n2=n2,nexn
        nexn=n1+n2

n=int(input("enter limit:"))
fibo(n)
print()