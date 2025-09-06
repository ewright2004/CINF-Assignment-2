def palindrome(str):
    return str == str[::-1]

user_input = input("Enter a word: ")
if palindrome(user_input):
    print("Palindrome")
else:
    print("Not a palindrome")