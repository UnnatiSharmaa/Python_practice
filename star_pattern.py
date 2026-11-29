# end="" : this do not adds a new line :)
n=int(input( "enter any integer value "))
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("\n")