l=["harry","Unnati","Riyashreyaan","shreya","an"]

def rem(l,word):
    n=[]
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
        # l.remove(word)
    return n

print(rem(l,"an"))
