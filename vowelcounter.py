str = input("Enter a sentence or word:")
vowels = "aeiouAEIOU"
vcount = sum(1 for char in str if char in vowels)
print("Number of vowels:", vcount)