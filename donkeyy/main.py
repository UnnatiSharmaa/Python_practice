from module import myfunc
print(__name__)

p="party"


def party():
    global p
    p="event"
    print(p)
party()
print(p)


l=[6,8,9,66,888]
# index=0
# for item in l:
#     index +=1
#     print(f"the item no. {index} is {item}")
#this can be simplified using enumerate function
for index,item in enumerate(l):
    print(f"the item no. {index} is {item}")
