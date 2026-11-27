def fact(n):
    if n <= 1:
        return 1
    else:
        return n * fact(n - 1)


def sum(n):
    if n == 0:
        return 0
    else:
        return n + sum(n - 1)


print("1=factorial")
print("2=sum")
n = int(input("enter n value:"))
c = int(input("enter your choice"))
if c == 1:
    print("factorial=", fact(n))
elif c == 2:
    print("sum=", sum(n))
else:
    print("try again")