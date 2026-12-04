"""The actual work. This file knows nothing about the agent."""


def fibonacci_up_to(limit):
    numbers = []
    a, b = 0, 1
    while a <= limit:
        numbers.append(a)
        a, b = b, a + b
    return numbers
