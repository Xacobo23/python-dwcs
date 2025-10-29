# I have provided you with two lists. words and definitions:

words = ["List", "Dictionary", "Array"]

definitions = ["Ordered array of objects", "Unordered array of key-value pairs", "Mathematic definition"]

 
# Use loops in both sections.
# Create a dictionary called cooldictionary where you use words for keys and definitions for values
# Print the dictionary with the following format:
#                The contents of the dictionary are:

#                      List: Ordered array of objects

#                      Dictionary: Unordered...

#                      ...

x=0
cooldictionary = {}
while x<3:
    cooldictionary [words[x]]=definitions[x]
    x+=1
    
print("The contents of the dictionary are:\n")
for key, value in cooldictionary.items():
    print("\t"+key+" : "+value+"\n")