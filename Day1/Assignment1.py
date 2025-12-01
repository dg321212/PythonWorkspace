# Check if the first and last number of a list is same

numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]

def compare(numbers):
    print('Given list: ', numbers)
    firstNumber = numbers[0]
    lastNumber = numbers[-1]
    print('result is ', firstNumber is lastNumber)

compare(numbers_x)
compare(numbers_y)