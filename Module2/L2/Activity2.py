#text=''
#for i in range(5):
 #text=text+str(i)
 #text=str(i)+text
 #print(text)
string1=input("enter a string")
string2=''
for i in string1:
    string2=i+string1
print("The original string is:",string1)
print("The Reversed string is:",string2)