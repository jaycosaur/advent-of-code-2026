dict = {}

with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = int(line.strip())
        if line in dict:
            dict[line] += 1
        else:
            dict[line] = 0

x = [x for x in dict.items()]
x.sort(key=lambda x: x[1], reverse=True)


top_3_keys = [a[0] for a in x[0:3]]

print(top_3_keys)

product = 1
for a in top_3_keys:
    product *= a

print(product)
