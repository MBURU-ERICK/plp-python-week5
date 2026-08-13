word = input("Enter a word: ")
count = 0
#Loop to print word and count
for letter in word:
    count += 1
    print(f"{count}.{letter}")

