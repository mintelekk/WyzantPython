def lesson5():
    task = {
        "name": "Research",
        "status": "Pending"
    }

    updated_task = {
        #**task means unpacking a dictionary into keyword arguments
        **task,
        "status": "Completed"
    }

    print(task)
    print(updated_task)
#Function composition means combining multiple functions so the output of one becomes the input of another.
def lesson6():
    def add_five(number):
        return number + 5


    def multiply_two(number):
        return number * 2


    def subtract_three(number):
        return number - 3


    def calculate(number):
        result = add_five(number)
        result = multiply_two(result)
        result = subtract_three(result)

        return result

    print(calculate(10))
#A closure is a function that remembers variables from the function that created it, even after that outer function has finished executing.
def lesson7():
    def create_multiplier(multiplier):

        def multiply(number):
            return number * multiplier

        return multiply


    double = create_multiplier(2)

    triple = create_multiplier(3)


    print(double(10))
    print(triple(10))
#Recursion occurs when a function calls itself to solve a problem.
def lesson8():
    def countdown(number):

        if number == 0:
            print("Finished!")
            return

        print(number)

        countdown(number - 1)

    countdown(5)

def main():
    lesson5()
    #lesson6()
    #lesson7()
    #lesson8()

if __name__ == "__main__":
    main()