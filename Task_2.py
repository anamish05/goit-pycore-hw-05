import re
from typing import Callable, Generator                     # import modules to create generator function

# this function is a generator of amounts found in text
def generator_numbers(text:str) -> Generator[float,None,None]:
    amounts=re.findall(r"\b\d+(?:\.\d+)?\b",text)          # read the text and find all numbers and decimals
    for am in amounts:                                     # yield every amount
        yield float(am)

#this function uses generator as a parameter to calculate a total sum of amounts
def sum_profit(text:str, func:Callable[[str],Generator[float,None,None]]) -> float:
    return sum(func(text))                                 

# testing a generator
text="Загальний дохід працівника складається з декількох частин:" \
" 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income=sum_profit(text,generator_numbers)
print(f"Total income is: {total_income}")