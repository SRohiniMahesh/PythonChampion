#Vowels and consonants Count
vowels=0
consonants=0
spaces=0
sentence=input("enter a sentence")
for ch in sentence:
    if ch ==" ":  
      spaces+=1
    elif ch.isalpha():
       if ch.lower() in "aeiou":
          vowels+=1
       else:
          consonants+=1
print(f"vowels:{vowels},consonants:{consonants},spaces:{spaces}")   