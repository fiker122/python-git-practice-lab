sentence = input("Enter a sentence: ")

# Convert to lowercase so Python and python count as the same word.
words = sentence.lower().split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)
