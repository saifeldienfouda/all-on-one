mylist = []
for i in range(5):
    word = input("enter wordr:")
    mylist.append(word)
smallest = 100
smallest_word = ""
for i in mylist:
    if len(i) < smallest :
        smallest = len (i)
        smallest_word = [i]
    elif len(i) == smallest:
        smallest_word.append(i)

print(smallest)
print(smallest_word)
