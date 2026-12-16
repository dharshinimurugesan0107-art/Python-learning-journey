word=input("Enter a word to check palidrome: ").lower()
if (word == word[::-1]):
    print("Palindrome!")
else:
    print("Not a palindrome")
