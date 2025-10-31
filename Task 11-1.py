def count(My_List):
    if My_List == []:
        return 0
    if len(My_List) == 1:
        return 1

    mid = len(My_List) // 2
    left = count(My_List[:mid])
    right = count(My_List[mid:])
    return left + right

print(count([8, 12, 6, 1, 999]))
