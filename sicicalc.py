def si(p,t,r):
    si=float((p*t*r)/100)
    return si

def ci(p,t,r):
    ci=float(p*((1+r)/100)**(t-1))
    return ci


while True:
    print("1=interest calulation and difference")
    print("2=exit")
    c=int(input("enter your choice:"))
    
    if c==1:
        p=float(input("Enter principle amount in USD:"))
        t=float(input("Enter time in years"))
        r=float(input("Enter rate in decimals"))
        si=si(p,t,r)
        ci=ci(p,t,r)
        print("Simple Interest:",si)
        print("Compuond interest:",ci)
        print("Difference in interests:",ci-si)
    elif c==2:
        break

    else:
        print("try again")
        

