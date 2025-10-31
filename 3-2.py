def Frequency(string):
    words = string.split()
    frequency = {}

    for i in words:
        if i in frequency:
            frequency[i] += 1
        else:
            frequency[i] = 1
    return frequency
test = input("plz input a gomla!!")
print(Frequency(test))