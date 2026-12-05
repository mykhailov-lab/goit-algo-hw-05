from typing import Callable 
import re

def generator_numbers(text: str):  # функція приймає текст

    pattern = r'(?<!\S)\d+\.\d+(?!\S)'  # регулярний вираз для пошуку чисел з плаваючою комою та відокремлення з обох кінців пробілами
    raw_numbers = re.findall(pattern, text)  # метод findall() знаходить числа в тексті
    for number in raw_numbers:
        yield float(number)
        
def sum_profit(text: str, func: Callable):  # функція приймає текст та функцію для обчислення суми

    return sum(func(text))  # повертає суму чисел, які були знайдені у тексті

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")