#factorial by Recursion
# def fact (n):
#     if(n==1 or n==0):
#         return 1
#     return n*fact(n-1)

# n=int(input("enter value"))
# print(fact(n))

#Greatest of 3 numbers fuction
def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c
print(greatest(4,8,1))