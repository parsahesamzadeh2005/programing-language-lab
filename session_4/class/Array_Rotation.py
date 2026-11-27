numbers = [1, 2, 3, 4, 5]
k = 2

for i in range(k):
    last_item = numbers.pop()
    numbers.insert(0, last_item)
print("Rotated:", numbers)