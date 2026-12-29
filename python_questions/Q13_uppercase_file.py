try:
    with open("message.txt", "r") as file:
        text = file.read()

    print(text.upper())

except FileNotFoundError:
    print("Error: message.txt was not found.")
