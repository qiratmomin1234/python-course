word = input ("enter your own word")
char = input ("enter a character you want to find in your word: ")

i = 0
count = 0

while (i < len(word)):
    if (word[i] == char):
        count = count + 1
    i = i + 1

print ("the total number of times", char, "was repeated in your word is: ", count) 