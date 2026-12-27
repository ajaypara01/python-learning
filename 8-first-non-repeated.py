input_str = "rogramming"

for char in input_str:
    if input_str.count(char) == 1:
        print(f"The first non-repeated character is: {char}")
        break
else:
    print("No non-repeated character found.")