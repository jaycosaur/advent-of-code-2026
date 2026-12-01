dict = {}

with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = int(line.strip())
        if line in dict:
            dict[line] += 1
        else:
            dict[line] = 0

x = [x for x in dict.items()]
x.sort(key=lambda x: x[1])


bottom_3_keys = [a[0] for a in x[0:3]]

print(bottom_3_keys)

product = 1
for a in bottom_3_keys:
    product *= a

print(product)
