# Check Palindrom number

number1 = 121
number2 = 125

def checkPalindrome(number):
    original = number
    reverse = 0
    while(number > 0):
        lastDigit = number % 10
        reverse =  (reverse * 10) + lastDigit
        number= number//10
    if original == reverse:
        print('Yes, given number: ' + str(original) + ' is Palindrome')
    else:
        print('No, given number: ' + str(original) + ' is not Palindrome')

checkPalindrome(number1)
checkPalindrome(number2)