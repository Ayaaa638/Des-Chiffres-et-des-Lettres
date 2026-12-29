import random

ERROR_MESSAGE_EMPTY = "Your expression can't be empty."
ERROR_MESSAGE_INVALID = "You entered a wrong expression, make sure that the entered numbers are in the random generated list and check your operators."
ERROR_MESSAGE_OVERUSED = "You can't write a number multiple times."
ERROR_MESSAGE_DIVISION_NOT_EXACT = "You can't divide numbers that don't give an exact result."
ERROR_MESSAGE_LETTERS_NOT_ALLOWED = "You can't enter letters."

def target():
    target = random.randint(100,999)
    """Requirements A1
    Generate and return a random integer between 100 and 999."""
    return target
real_target = target()
print(real_target)


def random_numbers():
    numbers = [25,50,75,100,1,2,3,4,5,6,7,8,9,10]
    random_numbers = random.sample(numbers,6)
    """Requirements A2
    Generate and return a list of six distinct random numbers."""
    return random_numbers
selection = random_numbers()
print(selection)

def check_user_expression(operation):
    if operation == "":
            raise ValueError(ERROR_MESSAGE_EMPTY)
    


def check_expression(operation, operators, selection):
    """Requirements A3
    Check if the entered expression is valid.
    If expression is empty, or the characters are not in the selection or operators, raise a ValueError
    If a number is used more times than it appears in the selection, raise a ValueError.s
    """   
    for ch in operation :
        print(ch)
        if (ch.isdigit() and int(ch) not in selection) or (ch not in operators and not ch.isdigit()) :
            raise ValueError(ERROR_MESSAGE_INVALID)
        if ch.isdigit() and operation.count(ch) > selection.count(int(ch)):
            raise ValueError(ERROR_MESSAGE_OVERUSED)
        

def read_and_parse_operation(operation, operators, entered_numbers, constructed_number):
    for ch in operation:
        if ch.isdigit():
            constructed_number += ch
        elif ch in operators:
            if constructed_number != "":
                entered_numbers.append(constructed_number)
                constructed_number = ""
            entered_numbers.append(ch)
        elif ch == " ":
            if constructed_number != "":
                entered_numbers.append(constructed_number)
                constructed_number = ""
        else:
            raise ValueError(ERROR_MESSAGE_LETTERS_NOT_ALLOWED)
    if constructed_number != "":
        entered_numbers.append(constructed_number)
        constructed_number = ""
   
        


    check_expression(entered_numbers, operators, selection)


def operation (random_numbers):
    """Requirements A3
    Perform the operation based on user input.
    Prompt the user to enter an operation, validate it, and construct a list of entered numbers"""
    operation = input("Enter your operation")
    operators = ["+","-","*","/","(",")"]
    entered_numbers = []
    constructed_number = ""
    try:
        check_user_expression(operation)
        read_and_parse_operation(operation, operators, entered_numbers, constructed_number)
        for ch in entered_numbers:
            if ch in operators:
                ch = compute_operators(ch)
        result = eval(operation)
        print("The result of your operation is: ", result)
        return result
    except ValueError as error:
        print(error)
               
        
    print(entered_numbers)

def compute_operators(ch):
    if ch == "/":
        return "//"
    else:
        return ch 

def check_division(a, b):
    if a % b != 0:
        raise ValueError(ERROR_MESSAGE_DIVISION_NOT_EXACT)


#A4
def difference_real_target_result(real_target, result):
    print("The difference between the target and the result is :",abs(real_target - result))

#A5   
def compute_score(real_target, result):
    score = 100 - (abs(real_target - result)/10)
    return score 
    
     

result=operation(selection)
print(result)
difference_real_target_result(real_target, result)
score = compute_score(real_target, result)
print("Your score is: ", score)
    
