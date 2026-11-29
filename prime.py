n=int(input())
k=True
for i in range(2,int(n/2)+1):
    if(n%i==0):
        k=False
    
    
    i+=1
if(k==True):
    print("Prime no.")
else:
    print("Not a prime")