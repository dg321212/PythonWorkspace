# Extract each digit from an integer in reverse order

number = 7536

def reverseNumber(number):
    reverseString = ''

    while(number > 0):
        lastDigit = number % 10
        number = number // 10
        if number > 0: 
            reverseString = reverseString + str(lastDigit) + ' '
        else:
            reverseString = reverseString + str(lastDigit)
    
    print(reverseString)

reverseNumber(number)