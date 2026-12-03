from functools import reduce

#AI agent application: Use pure functions to evaluate tasks, rank search results, process prompts, and transform retrieved information.
def calculate_total(price, tax_rate):
    tax = price * tax_rate
    total = price + tax
    return total

def lesson1():

    # Execute function
    result = calculate_total(100, 0.08)

    print(result)

#A higher-order function is a function that accepts another function as an argument or returns a function.
def add_five(number):
    return number + 5

def calculate(operation, number):
    return operation(number)

def lesson2():
    
    result = calculate(add_five, 10)

    print(result)

#A lambda is a small anonymous function that can be written in one line.
def lesson3():
    multiply = lambda x, y: x * y

    result = multiply(5, 4)

    print(result)
#Lambda can also be in sorting functions
def lesson3_2():
    arr = [(0,1), (4,-2), (5, 0), (7,-1)]
    arr.sort(key=lambda x: x[1])
    print(arr)
#Iterables are lists, tuples, strings or range() and more
#Map: Applies a function to every item.
def lesson4():
    numbers = [1, 2, 3, 4]

    squared = list(map(lambda x: x * x, numbers))

    print(squared)
#Filter: Keeps items that satisfy a condition.
def lesson4_2():
    numbers = [1, 2, 3, 4, 5, 6]

    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

    print(even_numbers)
#Reduce: Combines multiple items into one result.
#numbers is the iterable and lambda is the reduction formula.
def lesson4_3():

    numbers = [1, 2, 3, 4]

    total = reduce(lambda x, y: x + y, numbers)

    print(total)
def main():
    #lesson1()
    #lesson2()
    #lesson3()
    #lesson3_2()
    #lesson4()
    #lesson4_2
    lesson4_3()

if __name__ == "__main__":
    main()