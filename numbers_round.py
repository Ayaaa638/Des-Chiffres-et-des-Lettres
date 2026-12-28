import random
def target():
    target = random.randint(100,999)
    """Generate and return a random integer between 100 and 999."""
    return target
print(target())


def random_numbers():
    numbers = [25,50,75,100,1,2,3,4,5,6,7,8,9,10]
    random_numbers = random.sample(numbers,6)
    """Generate and return a list of six distinct random numbers."""
    return random_numbers
selection = random_numbers()
print(selection)
    
def operation (random_numbers):
    operation = input("Enter your operation")
    operators = ["+","-","*","/","(",")"]
    entered_numbers = []
    constructed_number = ""

    for ch in operation:
        if ch.isdigit():
            constructed_number += ch
        elif ch in operators:
            if constructed_number != "":
                entered_numbers.append(int(constructed_number))
                constructed_number = ""
            entered_numbers.append(ch)
        elif ch == " ":
            if constructed_number != "":
                entered_numbers.append(int(constructed_number))
                constructed_number = ""
        else:
            if ch not in random_numbers() or ch not in operators:
                raise ValueError("You entered a wrong expression ")
            
    if constructed_number != "":
        entered_numbers.append(int(constructed_number))

#for ch in entered_numbers:
   #if ch.isdigit():

        


    print(entered_numbers)
operation(selection)

#try:
    #operation = input("Enter your operation")
    

