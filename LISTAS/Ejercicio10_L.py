numero = [50, 75, 46, 22, 80, 65, 8]
max = 0
min = 1000000000000
for num in numero:
    if max < num:
        max = num
    if min > num:
        min = num
print (max)
print (min)