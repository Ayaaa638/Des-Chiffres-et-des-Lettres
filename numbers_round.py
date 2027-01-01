import random

from letters_round import score

ERROR_MESSAGE_EMPTY = "Your expression can't be empty."
ERROR_MESSAGE_INVALID = "You entered a wrong expression, make sure that the entered numbers are in the random generated list and check your operators."
ERROR_MESSAGE_OVERUSED = "You can't write a number multiple times."
ERROR_MESSAGE_DIVISION_NOT_EXACT = "You can't divide numbers that don't give an exact result."
ERROR_MESSAGE_SUBTRACTION = "You can't subtract a bigger number from a smaller one." #A CIORRIGER
ERROR_MESSAGE_CHARACTERS_NOT_ALLOWED = "You can't enter characters that are not operators or numbers."
allowed_characters = "0,1,2,3,4,5,6,7,8,9,+,-,*,/,(,), "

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
    for ch in operation :
            print(ch)
            if ch not in allowed_characters:
                raise ValueError(ERROR_MESSAGE_CHARACTERS_NOT_ALLOWED)
    
def check_expression(entered_numbers,operators):
    for ch in entered_numbers:
        if (ch.isdigit() and int(ch) not in selection) or (ch not in operators and not ch.isdigit()):
            raise ValueError(ERROR_MESSAGE_INVALID)
        if ch.isdigit() and entered_numbers.count(ch) > selection.count(int(ch)):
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
    if constructed_number != "":
        entered_numbers.append(constructed_number)
        constructed_number = ""

    check_expression(entered_numbers, operators)

    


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
        result = compute_with_parentheses(entered_numbers)
        print("The result of your operation is: ", result)
        return result
    except ValueError as error:
        raise error
               
        
    print(entered_numbers)


def check_division(a, b):
    if a % b != 0:
        raise ValueError(ERROR_MESSAGE_DIVISION_NOT_EXACT)

def compute_operation(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        if a - b < 0:
            raise ValueError(ERROR_MESSAGE_SUBTRACTION)
        else:
            return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        check_division(a, b)
        return a // b

def compute_without_parentheses(entered_numbers):
    i = 0
    while i < len(entered_numbers):
        if entered_numbers[i] in ["*","/"]:
            result = compute_operation(int(entered_numbers[i-1]), int(entered_numbers[i+1]), entered_numbers[i])
            entered_numbers[i-1:i+2] = [result]
        else:
            i += 1
    i = 1
    while len(entered_numbers) > 1:
        result = compute_operation(int(entered_numbers[i-1]), int(entered_numbers[i+1]), entered_numbers[i])
        entered_numbers[i - 1 : i + 2] = [result]        

    return int(entered_numbers[0])


def compute_with_parentheses(entered_numbers):
    while ")" in entered_numbers:
        index_end = entered_numbers.index(")")
        index_start = index_end - 1
        while entered_numbers[index_start] != "(":
            index_start -= 1
        values_in_parentheses = entered_numbers[index_start + 1 : index_end]    
        result = compute_without_parentheses(values_in_parentheses)
        entered_numbers[index_start : index_end + 1] = [result]
    
    print (entered_numbers)
    return compute_without_parentheses(entered_numbers)



#A4
def difference_real_target_result(real_target, result):
    print("The difference between the target and the result is :",abs(real_target - result))

#A5   
def compute_score(real_target, result):
    s = 100 - (abs(real_target - result)//10)
    return s 
    
def numbers_round():
    try:
        result=operation(selection)
        print(result)
        difference_real_target_result(real_target, result)
        s = compute_score(real_target, result)
        print("Your score is: ", s)
    except ValueError as error:
        print(error)
    
