from __future__ import annotations

from typing import Callable, Generic, Iterator, Any, TypeVar, Self
from dataclasses import dataclass, fields

from .functions import clamp



@dataclass
class SupportsKV:
    '''
    "Supports key-value"
    
    A dataclass such that `for property, value in class_instance` can be used to iterate over the classes' defined fields.
    
    Inheritors must also be dataclasses themselves.
    '''
    
    def __iter__(self) -> Iterator[tuple[str, Any]]:
        class_properties: list[tuple[str, Any]] = []
        for field in fields(self):
            # Due to python shenanigans, the second set of parenthesis turns the argument into a tuple
            class_properties.append((field.name, getattr(self, field.name)))
        return iter(class_properties)
        
            


T = TypeVar('T')
V = TypeVar('V')
@dataclass
class Pair(Generic[T, V], tuple[T,V]):
    '''
    Like a Tuple, but locked to only two items of specific datatypes, such that the datatype at one slot cannot be placed into the other, and vice-versa.
    
    Can be used for returning multiple outputs from a function, without the unwieldyness of a dictionary or the headaches of unpacking an arbitrary Tuple.
    
    Supports unpacking syntax (i.e., `value_one, value_two = Pair(a, b)`).
    '''
    left: T
    right: V
    
    def __new__(cls, a: T, b: V) -> Self:
        return super().__new__(cls, [a, b])
    
    def __init__(self, a: T, b: V) -> None:
        self.left = a
        self.right = b
        
    def __str__(self) -> str:
        return "Pair<%s, %s>" % (self.left, self.right)
    
   
    def __eq__(self, value: object) -> bool:
       
        if isinstance(value, Pair):
            return value.left == self.left and value.right == self.right
        
        return False
    
    
    


        
        


    
S = TypeVar('S')
class RandomAccessIterator(Generic[S]):
    '''
    An iterator that supports various random-access methods– moving the position forwards and back, peeking multiple positions in either direction.
    
    Generally "not an iterator", but useful for my purposes.
    '''
    
    iterator_items: list[S] = []
    
    # iterator index is defined such that it automatically clamps on set
    __internal_index: int = -1
    @property
    def current_index(self) -> int:
        return self.__internal_index
    
    @current_index.setter 
    def current_index(self, value: int):
        self.__internal_index = clamp(value, 0, len(self.iterator_items) - 1)
        
        
    
    
    def __init__(self, items: list[S]) -> None:
        self.iterator_items = items
        
    
    # Okay, yeah, this was a bad idea to begin with, lol
    # Do *not* do this
    # This is not a place of honor
    # Nothing valued is here
    #
    #def push(self):
    #    '''
    #    "Saves" the iterator's current position in a stack-like formation.
    #    
    #    "Pop" must be called in the same way, as if contending with a stack, at the end of the given function, 
    #    lest the iterator's position be completely thrown off.
    #    '''
    #    self.__positions.append(self.current_index)
    #
    #    
    #def pop(self):
    #    '''
    #    "Loads" the iterator's current position based on the last time `push` was called.
    #    '''
    #    self.current_index = self.__positions.pop()
        
    
    
    
    def has_previous(self) -> bool:
        '''
        Returns whether the iterator is "parked" at its list's lower bounds.
        '''
        return self.current_index != 0
    
    
    
    def has_next(self) -> bool:
        '''
        Returns whether the iterator is "parked" at its list's upper bounds.
        '''
        return self.current_index != len(self.iterator_items) - 1
    
    
    
    def is_at_bounds(self) -> bool:
        '''
        return whether the iterator is "parked" at either of its bounds.
        '''
        return not self.has_next() or not self.has_previous()
    
    
    
    def __try_get(self, index: int) -> Pair[S, bool]:
        '''
        Gets the item at the given index, as well as whether the access succeded.
        
        If the index is out of bounds, will instead return the last item (if `index >= len`) or the first item (if `index < 0`)
        
        This behavior governs almost all of the iterator's functions (even if it is a little ugly)
        '''
        
        # Accessing out-of-bounds returns the last valid item in that direction (sacrifices negative-indexing to index from the last-item down, but this makes the iterator more useful for what I'm attempting to do)

        should_change_index = True
        if index >= len(self.iterator_items): 
            should_change_index = False
            index = len(self.iterator_items) - 1
            
        if index < 0:
            should_change_index = False
            index = 0
            
        return Pair(self.iterator_items[index], should_change_index)
    
    
        
    def peek(self, offset: int = 0) -> S:
        '''
        Returns the next item (or, if `offset` is specified, the `next + offset` item), without updating the iterator's index.
        '''
        return self.__try_get(self.current_index + 1 + offset).left

            
    
    def next(self) -> S: 
        '''
        Returns the next item in the iterator, incrementing the iterator's index by one.
        
        To clarify, if `RandomAccessIterator.next()` had never been called, then the element returned will be the first (index 0), then a subsequent call returns the second, etc.
        
        This is because the iterator technically starts at index -1, with anything that updates the index setting it to 0.
        '''
        self.current_index += 1
        return self.__try_get(self.current_index).left
        
    
    
    def previous(self) -> S:
        '''
        Returns the previous item in the iterator, decrementing the iterator's index by one.
        '''
        self.current_index -= 1
        return self.__try_get(self.current_index).left
    
    

    def peek_n(self, n_items: int, offset: int = 0) -> list[S]:
        '''
        Returns the next N items in the iterator as a list, *without* updating its position.
        
        If `offset` is specified, will return the next N items from its current position + `offset`.
        '''
        
        at = clamp(self.current_index + offset, 0, len(self.iterator_items) - 1)
        
        found_items = []
        
        for n in range(n_items):
            item, success = self.__try_get(at + n)
            if not success: # Indexing out-of-bounds is how we know when to stop gathering items
                break
            found_items.append(item)
        
        return found_items
        
        
            
    def next_n(self, n_items: int) -> list[S]:
        '''
        Returns the next N items in the iterator as a list, incrementing the iterator as it goes, stopping pre-emptively if the end of the iterator's items is reached.
        
        This means that, if called on an iterator at its upper bounds, it will return an empty list.
        '''
        found_items = self.peek_n(n_items)
        self.current_index += n_items
        
        return found_items
    
    
    
    def previous_n(self, n_items: int) -> list[S]:
        '''
        Returns the previous N items in the iterator as a list, decrementing the iterator as it goes, stopping pre-emptively if out-of-bounds is reached.
        
        The returned list will be ordered in the direction of the iterator, rather than the direction searched (the last item found first, first item found last, essentially list.reverse() called before returning).
        '''
        found_items = self.peek_n(n_items, -n_items)
        self.current_index -= n_items
        return found_items
    
    
    
    def peek_until(self, predicate: Callable[[S], bool], offset: int = 0):
        '''
        Similar to `peek_n`, but instead of specifying a number of elements, a predicate is instead given, and the iterator's items will be collected up to and including the first item to fail the predicate.
        
        Follows all of the same rules that peek_n does, meaning iteration will also be stopped pre-emptively upon reaching the end of the iterator's items.
        '''
        at = clamp(self.current_index + offset, 0, len(self.iterator_items) - 1)
        
        found_items = []
        passed = True

        while passed:
            item, success = self.__try_get(at)
            at += 1
            if not success:
                break
            found_items.append(item)
            passed = predicate(item)
            
        return found_items
            
    
    def next_until(self, predicate: Callable[[S], bool]):
        '''
        Similar to `next_n`, but a predicate is given instead of a number of elements, and the iterator's items will be collected up to and including the first item to fail the predicate, incrementing the iterator respectively.
        '''
        found_items = self.peek_until(predicate)
        self.current_index += len(found_items)
        return found_items
    
    
    def previous_until(self, predicate: Callable[[S], bool]):
        '''
        Similar to `previous_n()`, but a predicate is given instead of a number of elements, and the iterator's items will be collected up to and including the first item to fail the predicate, incrementing the iterator respectively.
        
        Follows all of the same rules as `previous_n()`
        '''
        # Alas, I have to actually *write logic* and can't just cleverly re-use my peek methods
        found_items = []
        passed = True
        
        while passed:
            item, success = self.__try_get(self.current_index)
            self.current_index -= 1
            if not success:
                break
            found_items.append(item)
            passed = predicate(item)
        
        return found_items
        
        
    