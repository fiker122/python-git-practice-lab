total = 0

# Read each line from numbers.txt.
with open("numbers.txt", "r") as file:
    for line in file:
        try:
            number = int(line.strip())
            total += number
        except ValueError:
            # Skip invalid text such as abc.
            continue

print("Sum =", total)
