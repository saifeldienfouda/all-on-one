x = int(input("enter numper"))
y = int(input("enter numper"))
for i in range (x , y+1) :
    if i % 5 == 0 and i % 7 == 0 :
        print(i)