def greedy(total):
    coins = [500, 100, 50, 10]
    counts = []
    for i in coins:
        count = total // i
        counts.append(count)
        total = total - count * i
    return counts

print(greedy(1880))  