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
print(random_numbers())
    

