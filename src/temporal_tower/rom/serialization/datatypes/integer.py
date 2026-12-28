from __future__ import annotations

from typing import Self

from ....utils.functions import clamp
from ....utils.classes import Pair

from ..classdef import AutoSerializable


        
class RangedInteger(AutoSerializable, int):
    '''
    An integer constrained to a range.
    '''
    
    
    SIZE_IN_BYTES: int
   
    LOWER_BOUNDS: int
    UPPER_BOUNDS: int
    
    
    # Anything that makes an integer of a RangedInteger type will always be constrained to its bounds
    # I considered making it truncate instead– it'd be a bit faster.
    # But it'd also be confusing, and I'm making this in Python, so it's not like the program is going to be winning any races anyways.
    def __new__(cls, x: int) -> Self:
        return int.__new__(cls, clamp(x, cls.LOWER_BOUNDS, cls.UPPER_BOUNDS))
        
    
    def serialize(self) -> bytes: 
        return self.to_bytes(self.SIZE_IN_BYTES, "little")
    
    
    @classmethod
    def deserialize(cls, data: bytes, start: int = 0) -> Pair[Self, int]: # type: ignore
        return Pair(cls(cls.parse_from_data(data, start)), cls.SIZE_IN_BYTES)
    
    
    @classmethod
    def parse_from_data(cls, data: bytes, start: int = 0) -> int:
        data_attained = data[start : (start + cls.SIZE_IN_BYTES) ]
        return int.from_bytes(data_attained, "little")
    
    
    def __add__(self, value: int) -> Self: 
        return self.__class__(super(RangedInteger, self).__add__(value))
    
    def __sub__(self, value: int) -> Self: 
        return self.__class__(super(RangedInteger, self).__sub__(value))
    
    def __mul__(self, value: int) -> Self:
        return self.__class__(super(RangedInteger, self).__mul__(value))
    
    def __floordiv__(self, value: int) -> Self: 
        return self.__class__(super(RangedInteger, self).__floordiv__(value))
    
    # TODO: implement something akin to the Nintendo DS's fixed-point division function
    # def __truediv__(self, value: int) -> float: ...
    
    def __mod__(self, value: int) -> Self: 
        return self.__class__(super(RangedInteger, self).__mod__(value))
    
    def __divmod__(self, value: int) -> tuple[Self, Self]: 
        val = super(RangedInteger, self).__divmod__(value)
        return self.__class__(val[0]), self.__class__(val[1])
    
    def __radd__(self, value: int) -> Self: 
        return self.__class__(super(RangedInteger, self).__radd__(value))
        
    def __rsub__(self, value: int) -> Self:
        return self.__class__(super(RangedInteger, self).__rsub__(value))
        
    def __rmul__(self, value: int) -> Self: 
        return self.__class__(super(RangedInteger, self).__rmul__(value))
    
    def __rfloordiv__(self, value: int) -> Self:
        return self.__class__(super(RangedInteger, self).__rfloordiv__(value))
        
    # def __rtruediv__(self, value: int, /) -> float: ...
    
    def __rmod__(self, value: int) -> Self:
        return self.__class__(super(RangedInteger, self).__rmod__(value))
    
    def __rdivmod__(self, value: int) -> tuple[Self, Self]: 
        val = super(RangedInteger, self).__rdivmod__(value)
        return self.__class__(val[0]), self.__class__(val[1])
        
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({int(self)})"
    
        
        


    
    
class SignedRangedInteger(RangedInteger, AutoSerializable):
    
    @classmethod
    def parse_from_data(cls, data: bytes, start: int = 0) -> int:
        data_attained = data[start : (start + cls.SIZE_IN_BYTES) ]
        return int.from_bytes(data_attained, "little", signed=True)
        
        # and I was so proud of my custom twos_complement function, too! But I'm just now learning, on Thursday, December 17th, 12:55 AM EST, the int class does it for you...
        # man... ah well
        #return twos_complement(data_attained, cls.UPPER_BOUNDS + 1) 
    
    
    def serialize(self) -> bytes:
        return self.to_bytes(self.SIZE_IN_BYTES, "little", signed=True)
        




class Uint8_t(RangedInteger):
    '''
    Unsigned 8-bit integer. Mimicks the `uint8_t` datatype from `pmdsky-debug`.

    Range: `[0, 255]`
    '''
    SIZE_IN_BYTES = 1
    LOWER_BOUNDS = 0
    UPPER_BOUNDS = 255



class Int8_t(SignedRangedInteger):
    '''
    Signed 8-bit integer. Mimicks the `int8_t` datatype from `pmdsky-debug`.

    Note: negative numbers are read from and to binary using the Two's Complement representation. 

    Read: https://en.wikipedia.org/wiki/Signed_number_representations#Two's_complement

    Range: `[-128, 127]`
    '''
    SIZE_IN_BYTES = 1
    LOWER_BOUNDS = -128
    UPPER_BOUNDS = 127



class Uint16_t(RangedInteger):
    '''
    Unsigned 16-bit integer. Mimicks the `uint16_t` datatype from `pmdsky-debug`.

    Range: `[0, 65,535]`
    '''
    SIZE_IN_BYTES = 2
    LOWER_BOUNDS = 0
    UPPER_BOUNDS = 65535


class Int16_t(SignedRangedInteger):
    '''
    Signed 16-bit integer. Mimicks the `int16_t` datatype from `pmdsky-debug`.

    Range: `[-32,768, 32,767]`
    '''
    SIZE_IN_BYTES = 2
    LOWER_BOUNDS = -32768
    UPPER_BOUNDS = 32767


class Uint32_t(RangedInteger):
    '''
    Unsigned 32-bit integer. Mimicks the `uint16_t` datatype from `pmdsky-debug`.

    Range: `[0, 4,294,967,295]`
    '''
    SIZE_IN_BYTES = 4
    LOWER_BOUNDS = 0
    UPPER_BOUNDS = 4294967295


class Int32_t(SignedRangedInteger):
    '''
    Signed 32-bit integer. Mimicks the `int32_t` datatype from `pmdsky-debug`.

    Range: `[-2,147,483,648, 2,147,483,647]`
    '''
    SIZE_IN_BYTES = 4
    LOWER_BOUNDS = -2147483648
    UPPER_BOUNDS = 2147483647
    