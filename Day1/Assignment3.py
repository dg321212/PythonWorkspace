# Return the count of a given substring from a string

word = 'Emma'
sentence = 'Emma is good developer. Emma is a writer'

def countOccurence(sentence, word):
    return sentence.count(word)

count = countOccurence(sentence, word)
print(word + ' appeared ' + str(count) + ' times')