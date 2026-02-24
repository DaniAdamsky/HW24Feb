#STARTER

import random


def get_random_between_1_10() -> int:
    """Return a random integer between 1 and 10 (inclusive)."""
    random_num = random.randint(1, 10)
    return random_num

def get_random_operation() -> str:
    """Return a random operation symbol: one of '+', '-', '*', '%'"""
    random_operator = random.choice(['+', '-', '*', '%'])
    return random_operator

def calc_result(num1: int, oper: str, num2: int) -> int:
    """Calculate and return the result of: num1 oper num2

    Supported operations: +, -, *, %

    Example:
        calc_result(7, '*', 3) -> 21
    """
    if oper == '+':
        return num1 + num2
    elif oper == '-':
        return num1 - num2
    elif oper == '*':
        return num1 * num2
    elif oper == '%':
        return num1 % num2

#MAIN CODE
num1 = get_random_between_1_10()
oper = get_random_operation()
num2 = get_random_between_1_10()
result = calc_result(num1, oper, num2)

print(f"{num1} {oper} {num2} = ?")
user_result = int(input('whats the result? '))

if result == user_result:
    print('Correct!')
else:
    print(f"Wrong.. the answer was {result}")

