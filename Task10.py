def bubble_sort(letters):
    n = len(letters)
    for i in range(n):
        for j in range(n - 1):
            if letters[j] > letters[j + 1]:
                letters[j], letters[j + 1] = letters[j + 1], letters[j]
    return letters

word1 = input("Enter first word: ")
word2 = input("Enter second word: ")

list1 = bubble_sort(list(word1.lower()))
list2 = bubble_sort(list(word2.lower()))

if list1 == list2:
    print("True")
else:
    print("False")