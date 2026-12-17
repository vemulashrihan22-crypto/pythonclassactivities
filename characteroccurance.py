word=input("enter your word: ")
letter=input("enter your letter: ")
cnt=0
for i in range(len(word)):
    if word[i]==letter:
        cnt=cnt+1
if cnt==0:
    print("letter not found")
else:
    print("letter found",cnt,"times")
