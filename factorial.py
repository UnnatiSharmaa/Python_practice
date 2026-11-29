n=int(input("enter any no. for getting its factorial : "))
fact=1
for i in range(1,n+1):
    fact=fact*i
    i+=1
print(f"factorial of {n}!= 6{ fact}")