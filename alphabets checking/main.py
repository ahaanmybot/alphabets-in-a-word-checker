word = input("Enter a word=")
letters = input("Enter a letter=")
if letters in word:
    print(f"The letter '{letters}' is present in the word '{word}'.")
else:
    print(f"The letter '{letters}' is not present in the word '{word}'.")