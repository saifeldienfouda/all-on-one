def quick(lst,k):
    pvt = lst[0]
    less = []
    greater = []
    for i in lst[1:]:
        if i <= pvt:
            less.append(i)
        else:
            greater.append(i)
    if k == 0:
        print("out of range")
    elif k > len(lst):
        print(f"out of range enter between {len(lst)}")
    elif len(greater) >= k :
            return quick(greater, k)
    elif len(greater) + 1 == k:
            return pvt
    else:
            return quick(less, k - len(greater)-1 )
k = int(input(("enter a num between (1:8) so that it is (1) the largest and (8) the smallest: ")))
print(quick([2, 3, 3, 6, 6, 8, 90, 55],k))
