from __future__ import annotations

from colorama import Fore, Style
from typing import Generic, TypeVar, MutableSequence, overload



def print_fatal_error(contents: str):
    '''
    A prettier print(), that prepends `"TemporalTower - FATAL:"` to the message in magenta, and subsequently calls exit(1).
    '''
    print(f"{Fore.LIGHTMAGENTA_EX}TemporalTower - FATAL: {Fore.LIGHTBLUE_EX}{contents}{Style.RESET_ALL}")
    exit(1)


def print_error(contents: str):
    '''
    A prettier print(), that prepends `"TemporalTower - ERROR:"` to the message in magenta.
    
    Similar output to typical python errors, but without the stack trace, for when such would be irrelevant/drown out the message itself (which I find normal errors to sometimes do)
    '''
    print(f"{Fore.LIGHTMAGENTA_EX}TemporalTower - ERROR: {Fore.LIGHTBLUE_EX}{contents}{Style.RESET_ALL}")
    
    

def print_warning(contents: str):
    '''
    A prettier print(), that prepends `"TemporalTower - WARN:"` to the message in yellow.
    '''
    print(f"{Fore.YELLOW}TemporalTower - WARN: {Fore.LIGHTBLUE_EX}{contents}{Style.RESET_ALL}")
    

def print_info(contents: str):
    '''
    A prettier print(), that prepends `"TemporalTower - INFO:"` to the message in cyan.
    '''
    print(f"{Fore.LIGHTCYAN_EX}TemporalTower - INFO: {Fore.LIGHTBLUE_EX}{contents}{Style.RESET_ALL}")
    
    
# TODO: drop calls to this function if not in debug mode(?) (as to not print debug messages when not relevant)   
def print_debug(contents: str):
    print(f"{Fore.WHITE}TemporalTower - DEBUG: {Fore.LIGHTBLUE_EX}{contents}{Style.RESET_ALL}")
    
 
 
def to_byte_notation(bytes_amt: int, precision: int = 3) -> str:
    '''
    Takes the given amount of bytes and formats it in byte notation, splitting it down at every three orders of magnitude and printing the result next to its unit.
    I.e.:
    ```python
        >>> to_byte_notation(10)
        # 10 B
        >>> to_byte_notation(10000)
        # 10.000 kB
        >>> to_byte_notation(23321234)
        # 23.321 MB
    ```
    
    `precision` can be specified to control exactly how many decimal places will be shown. Defaults to 3. Can be set to any negative value to prevent the value from being truncated at all.
    '''
    
    # If precision is positive, use it for fixed-point. If its negative (typically passed as -1) display the whole value
    precision_string = ""
    if precision > 0:
        precision_string = "{:,.%sf}" % precision
    else:
        precision_string = "{:,}"
    
    if bytes_amt >= 1000000000:
        gb = float(bytes_amt) / 1000000000
        return f"{precision_string.format(gb)} GB"
    elif bytes_amt >= 1000000:
        mb = float(bytes_amt) / 1000000
        return f"{precision_string.format(mb)} MB"
    elif bytes_amt >= 1000:
        kb = float(bytes_amt) / 1000
        return f"{precision_string.format(kb)} kB"
    else:
        return f"{bytes_amt} bytes"
    

def truncate_str(n: str, size_in_bytes: int) -> str:
    '''
    Truncates a string to `length` bytes, assuming PMD2's ascii encoding, where every character is one byte.
    '''
    return n[:size_in_bytes]
    
    
def truncate_int(n: int, size_in_bytes: int) -> int:
    '''
    Truncates an integer value to `size_in_bytes` bytes, cutting it off without necessarily rounding it.
    '''
    size = 2 ** (size_in_bytes * 8)
    return n & (size - 1)


def to_hex_str(n: int) -> str:
    '''
    Similar to `hex()`, but ensures that values below 16 will still have their leading zeroes digit, as otherwise, things like the `bytes` object fail to parse them.
    '''
    value_hexed = hex(n)
    # If there's only one character after the "0x", add an empty 0
    if len(value_hexed[2:]) == 1:
        value_hexed = "0x0" + value_hexed[2:]
    return value_hexed
    



@overload
def clamp(n: int, smallest: int, largest: int) -> int: ...
@overload
def clamp(n: float, smallest: float, largest: float) -> float: ...

def clamp(n, smallest, largest):
    '''
    Clamps a value N between `smallest` and `largest` (inclusive).
    '''
    return max(smallest, min(n, largest))




def is_in_range(n: int, smallest: int, largest: int, e: Exception | None = None) -> bool:
    '''
    Returns whether `n` is within the interval `[smallest, largest]`, (inclusive)
    '''
    
    if n < smallest or n > largest:
        return False
    
    return True




def assert_range(n: int, smallest: int, largest: int, e: Exception | None = None):
    if not is_in_range(n, smallest, largest):
        if not e:
            raise IndexError(f'Range assertion failed! {n} is not within the range of [{smallest}, {largest}]!')
        else:
            raise e



def indent_string(amount: int = 2, input: str = "") -> str:

    indent_complete = ""
    for i in range(amount):
        indent_complete += " "

    return indent_complete + input


def indent_string_list(amount: int, input_items: list[str]) -> list[str]:
    new_items: list[str] = []
    for string in input_items:
        new_items.append(indent_string(amount, string))
    return new_items



L = TypeVar('L')
def dual_index_list(lower: list[L], upper: list[L], index: int) -> L:
    '''
    Indexes an item from the two lists provided, as if they were stacked one on-top-of the other.
    
    Indexes within the bounds of `lower` fetch items normally, but indexes greater than its bounds will index `upper` as if both are a part of the same list, while still keeping them separate.
    
    I.e., if `lower` has 100 items and `upper` has 50, an index of 124 would return the 25th item in upper, and an index of 75 would return the 74th item in lower.
    
    Supports negative indexing (i.e., an index of -1 would return the last item in `upper`, an index of -60 would return the 89th item in `lower`)
    '''
    
    if abs(index) > len(lower) + len(upper):
        raise IndexError()
    
    if index < 0:
        index %= len(lower) + len(upper)
    
    if index > len(lower) - 1:
        index -= len(lower)
        return upper[index]
    else:
        return lower[index]
    


G = TypeVar('G')
def pop_n(iterable: MutableSequence[G], n: int, index: int = -1) -> list[G]:
    '''
    Pops `n` items from the given mutable iterable, and returns the items taken.
    
    This is done sequentially, meaning that every `pop` will be done after the previous one had already shifted the items down the list.
    
    Effectively, this means a given starting index will pop items forwards from that index.
    
    May raise IndexError if the end of the list is reached.
    '''
    collected_items = []
    for _ in range(n):
        collected_items.append(iterable.pop(index))
    return collected_items
    