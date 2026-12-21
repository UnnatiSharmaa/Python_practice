f=open("file.txt")
content =f.read()
if("star" in content):
    print("star is present")
else:
    print(0)
f.close()