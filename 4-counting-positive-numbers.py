num = [1,-2,3,-4,5,-6,7,-8,9,-10]

positive_count = 0
for n in num:
    if n > 0:
        positive_count += 1

print(f"The count of positive numbers in the list is: {positive_count}")