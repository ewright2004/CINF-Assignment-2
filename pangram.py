import string

sentence = "jinxed wizards pluck ivy from the big quilt"
alph = set(string.ascii_lowercase)
setletters = set(c for c in sentence if c.isalpha())
pangram = alph <= setletters
print(pangram)