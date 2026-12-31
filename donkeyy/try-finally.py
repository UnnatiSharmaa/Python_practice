try:
    a=int(input("hey, Enter a number : "))

    print(a)
except ValueError as e:
    print(e)
finally:
   print("hey im inisde of finally")
print("take care")
c=int(input())
b=int(input())
if(b==0):
    raise ZeroDivisionError("please dont do stupidity")
else:
 print(c/b)

print("nice try")