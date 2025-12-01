# Display numbers divisible by 5

numbers = [10, 20, 33, 46, 55]

def divisibleBy5(numbers):
    numbersDivisibleBy5 = []
    for number in numbers:
        if number % 5 == 0: numbersDivisibleBy5.append(number)
    print(numbersDivisibleBy5)

divisibleBy5(numbers)