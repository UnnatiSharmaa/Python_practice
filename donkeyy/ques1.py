with open("donkeyy/file.txt","r") as f:
    content =f.read()
   
    contentx=content.replace("Donkey","######")

with open("donkeyy/file.txt","w") as f:
    f.write(contentx)