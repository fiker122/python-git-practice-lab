total_sales = 0

# Read the sales numbers one line at a time.
with open("sales.txt", "r") as file:
    for line in file:
        try:
            number = int(line.strip())
            total_sales += number
        except ValueError:
            # Ignore a line that cannot be converted to an integer.
            continue

print("Total sales =", total_sales)
