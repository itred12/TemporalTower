from __future__ import annotations


from abc import ABC, abstractmethod
from typing import Any, TypeVar, Generic, Self, TYPE_CHECKING, override, Mapping
if TYPE_CHECKING:
    from _typeshed import ReadableBuffer
from inspect import get_annotations

from skytemple_files.common.string_codec import PMD2_STR_ENCODER
from skytemple_files.common import string_codec


from dataclasses import dataclass

from ..utils.functions import clamp
from ..utils.classes import SupportsKV, Pair

string_codec.init()

def twos_complement(value: int, bound: int) -> int:
    '''
    Takes an integer and returns its Two's Complement, based on the bound.
    
    The exact behavior depends on the sign of the number being passed through:
    
    - For a positive number `p`, this will return the number unmodified, up to and *excluding* the bound, after which it will return `(p - bound*2)`.
    I.e., with a bound of 128, the following outputs will be given:
    ```python
    >>> twos_complement(1, 2**7)
    # 1
    >>> twos_complement(127, 2**7)
    # 127
    >>> twos_complement(128, 2**7)
    # -128
    >>> twos_complement(129, 2**7)
    # -127
    >>> twos_complement(255, 2**7)
    # -1
    ```
    
    - For a negative number `n`, this function will instead reverse the Two's Complement process, returning `(bound*2) - abs(n)`
    ```python
    >>> twos_complement(-1, 2**7)
    # 255
    >>> twos_complement(-2, 2**7)
    # 254
    >>> twos_complement(-127, 2**7)
    # 129
    >>> twos_complement(-128, 2**7)
    # 128
    
    Read: "https://en.wikipedia.org/wiki/Signed_number_representations#Two's_complement"
    '''
    if value > 0:
        
        if value >= bound:
            # bit-shift left by 1 is equivalent to *2
            # I'm like... 65% certain that *2 automatically resolves to << 1 by whatever manner python is executed by the machine anyways,
            # but I do it like this here regardless because I felt like being fancy
            return value - (bound << 1) 
        else:
            return value
        
    else:
        return (bound << 1) + value # value is already negative, technically don't need to `abs` it. I just did so for clarity in the docstring.
        



@dataclass
class AutoSerializable(SupportsKV, ABC):
    '''
    A class that, when extended, will use any members of the extending class which themselves inherit `SupportsAutoSerialize` to automatically serialize/deserialize this object depending on its fields.
    
    For example, a class such that:
    ```python
    class Kalimba(AutoSerializable):
        first_base: Uint8_t
        some_pointer: Uint32_t
        another_value: Int16_t
    ```
    Will deserialize from a string of bytes such that the first byte will be used to initialize `first_base`, the next four for `some_pointer`, and the next two for `another_value`.
    
    The deserialization process will simply reverse this, iterating through this object's fields and using the new values bound to any `SupportsAutoSerialize` fields to re-form the object into bytes.
    '''
    
    @classmethod
    def get_serializable_fields(cls) -> Mapping[str, type[SupportsAutoSerialize | AutoSerializable]]:
        '''
        Returns a dictionary of all of this classes annotated fields that subclass `SupportsAutoSerialize` or `AutoSerializable`
        '''
        serializable_fields: dict[str, type[SupportsAutoSerialize[Any]] | type[AutoSerializable] ] = {}
        
        for field_name, kind in get_annotations(cls, eval_str=True).items():
            if issubclass(kind, SupportsAutoSerialize):
                serializable_fields[field_name] = kind
            if issubclass(kind, AutoSerializable):
                serializable_fields[field_name] = kind
        
        return serializable_fields
    
    
    
    @classmethod
    def deserialize(cls, data: bytes, start_index: int = 0) -> Pair[Self, int]:
        '''
        Deserializes the object from bytes, filling out all of its AutoSerializable or SupportsAutoSerializable fields from the bytes given, in order of definition within the class.
        '''
        self = cls()
        return self.deserialize_existing(data, start_index)
        
    

    def deserialize_existing(self, data: bytes, start_index: int = 0) -> Pair[Self, int]:
        '''
        Takes a bytes object and reads from the given start to set this object's properties. Can be done on an existing, pre-initialized object.

        Returns a pair of the object constructed and the amount of bytes consumed in the process.
        '''
        current_index = start_index
        
        for class_field, datatype in self.get_serializable_fields().items():
            deserialized_object, bytes_consumed = datatype.deserialize(data, current_index)
            setattr(self, class_field, deserialized_object)
            current_index += bytes_consumed
        
        return Pair(self, start_index - current_index)
    
    
    
    def serialize(self) -> bytes:
        '''
        Serializes this object into bytes, starting from the topmost annotated AutoSerializable or SupportsAutoSerializable field and working its way down.
        '''
        
        data = bytes()
        
        for class_field, datatype in self.__class__.get_serializable_fields().items():
            indv_data: SupportsAutoSerialize = getattr(self, class_field)
            data += indv_data.serialize()
            
        return data
    

    @abstractmethod
    def __eq__(self, value: object) -> bool: ...
    
    
    
    def serialize_write(self, data: bytearray, position: int):
        '''
        Takes all of the classes' serializable fields and writes those bytes into the bytearray given.
    
        # NOTE: THIS MODIFIES THE INPUT BYTES OBJECT. USE OR DON'T USE ACCORDINGLY.
        '''
        object_data = self.serialize()
        data[position : position + len(object_data)] = object_data
        
        

@dataclass
class AutoSerializableStaticSized(AutoSerializable, SupportsKV, ABC):
    '''
    Similar to AutoSerializable, but the static EXPECTED_SIZE field must be filled out by the inheriting class, of the objects expected size (in bytes). 
    
    This is to be used for structs that have a static (known), size– the program will throw an error if the resulting serialized object somehow does not meet that size.
    
    Can only be used with other `AutoSerializableStaticSized` classes, or `SupportsAutoSerializableStaticSized` classes.
    '''
    
    # Override to only pick statically-sized fields
    @classmethod
    def get_serializable_fields(cls) -> Mapping[str, type[AutoSerializableStaticSized] | type[SupportsAutoSerializeStaticSized[Any]] ]:
       
        serializable_fields: dict[str, type[AutoSerializableStaticSized | SupportsAutoSerializeStaticSized[Any]]] = {}
    
        for field_name, kind in get_annotations(cls, eval_str=True).items():
            if issubclass(kind, AutoSerializableStaticSized) or issubclass(kind, SupportsAutoSerializeStaticSized):
                serializable_fields[field_name] = kind
    
        return serializable_fields
    
    
    
    # It's a bit hack-y, and maybe a bit redundant, but I'll probably revisit this later once I start to use these classes more
    @classmethod
    def SIZE_IN_BYTES(cls) -> int:
        
        size = 0
        
        for field_name, kind in get_annotations(cls, eval_str=True).items():
            if issubclass(kind, AutoSerializableStaticSized):
                size += kind.SIZE_IN_BYTES()
            if issubclass(kind, SupportsAutoSerializeStaticSized):
                size += kind.SIZE_IN_BYTES
        
        return size
        

   
   
    def serialize(self) -> bytes:
        data = super().serialize()
        if self.SIZE_IN_BYTES() != len(data):
            # May replace with a custom exception type
            raise OverflowError(f"Class \"{self.__class__.__name__}\" failed to serialize into bytes! \nExpected: {self.SIZE_IN_BYTES()} B, but got {len(data)} B!") 
        return data
        



V = TypeVar("V")
class SupportsAutoSerialize(ABC, Generic[V]):
    '''
    A datatype that can be placed into AutoSerializable classes to be constructed from and into bytes in a set sequence.
    '''
    
    @abstractmethod
    def serialize(self) -> bytes:
        '''
        Takes the instance's value and serializes it back into a `bytes` object by this classes logic.
        '''
        ...
        

    
    @classmethod
    @abstractmethod
    def deserialize(cls, data: bytes, start: int = 0) -> Pair[Self, int]:
        '''
        Takes a bytes object and reads from the given start to construct this object.
        
        Returns a pair of the object constructed and the amount of bytes consumed in the process.
        '''
        ...
        
    
    
    
    
    @classmethod
    @abstractmethod
    def parse_from_data(cls, data: bytes, start: int = 0) -> V:
        '''
        Similar to `deserialize`, but reads the raw value that this class would contain.
        '''
        ...
        
        
    
    def serialize_write(self, data: bytearray, position: int):
        '''
        Takes the instances value and serializes it into bytes, before writing those bytes into the bytearray given.

        # NOTE: THIS MODIFIES THE INPUT BYTES OBJECT. USE OR DON'T USE ACCORDINGLY.
        '''
        object_data = self.serialize()
        data[position : position + len(object_data)] = object_data
        
        
class SupportsAutoSerializeStaticSized(SupportsAutoSerialize[V], ABC):
    '''
    An auto-serializable field that has a static size. 
    
    `SIZE_IN_BYTES` must be filled out by the inheriting class.
    '''
    SIZE_IN_BYTES: int    

        
  
T = TypeVar("T", bound=SupportsAutoSerialize[Any] | AutoSerializable)
class MemIterator:

    __data__: bytes 
    __cursor__: int

    @property
    def cursor(self) -> int:
        return self.__cursor__

    def __init__(self, data: bytes, *, cursor_start: int = 0) -> None:
        self.__data__ = data
        self.__cursor__ = cursor_start


    def feed(self, classtype: T) -> T:
        object_constructed, bytes_consumed = classtype.deserialize(self.__data__, self.__cursor__)
        self.__cursor__ += bytes_consumed
        return object_constructed



class NullTerminatedString(SupportsAutoSerialize, str):
    '''
    A string of varying length, whose end is demarcated by a null ("`\\00`") byte.
    '''
    
    
    def __new__(cls, object: ReadableBuffer | str, encoding: str = PMD2_STR_ENCODER, errors: str = "strict") -> Self:
        if isinstance(object, str):
            return str.__new__(cls, object)
        else:
            return str.__new__(cls, object, encoding)
    
    @classmethod
    def deserialize(cls, data: bytes, start: int = 0) -> Pair[Self, int]: # type: ignore
        string = cls.parse_from_data(data, start)
        return Pair(string, len(string) + 1)
    
        
        
    @classmethod
    def parse_from_data(cls, data: bytes, start: int = 0) -> Self:
        end_of_string = data.find(0, start)
        if end_of_string == -1:
            raise OverflowError(f"Null-terminated string could not find null in data: {data} !")
        
        return cls(data[start : end_of_string])
        
        
    def serialize(self) -> bytes:
        return bytes(self, PMD2_STR_ENCODER) + bytes([0])
        
    
    
        
        
class RangedInteger(SupportsAutoSerializeStaticSized[int], int):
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
        # I'm kindof sad my cool logic ended up being entirely redundant as I only learned that `to_bytes` was a native method of int *halfway through the week*
        # but ya win some, ya lose some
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
    
        
        


    
    
class SignedRangedInteger(RangedInteger, SupportsAutoSerializeStaticSized[int]):
    
    @classmethod
    def parse_from_data(cls, data: bytes, start: int = 0) -> int:
        data_attained = data[start : (start + cls.SIZE_IN_BYTES) ]
        return int.from_bytes(data_attained, "little", signed=True)
        
        # and I was so proud of my custom twos_complement function, too! But I'm just now learning, on Thursday, December 17th, 12:55 AM EST, the int class does it for you...
        # man... ah well
        #return twos_complement(data_attained, cls.UPPER_BOUNDS + 1) 
    
    
    def serialize(self) -> bytes:
        return self.to_bytes(self.SIZE_IN_BYTES, "little", signed=True)
        




class Uint8_t(RangedInteger, int ):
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
    

class Pointer(Uint32_t):
    '''
    A pointer to some other kind of data.
    
    I would make this generic, but I'm uncertain as to how I would verify or even resolve a pointer to a piece of data within the deserialization process!
    
    So this is just a Uint32_t with a glasses and a fake mustache
    '''
    
    
class Padding(RangedInteger):
    '''
    One-byte padding. Shouldn't hold any value.
    '''
    SIZE_IN_BYTES = 1
    LOWER_BOUNDS = 0
    UPPER_BOUNDS = 0
    

class Undefined1(Uint8_t):
    '''
    An undefined one-byte field. May not actually be a Uint8_t, but can be manipulated as such until more research is done on its actual nature.
    
    Mimicks the `undefined1` datatype from `pmdsky-debug`.
    '''


class Undefined2(Uint16_t):
    '''
    An undefined two-byte field. May not actually be a Uint16_t, but can be manipulated as such until more research is done on its actual nature.
    
    Mimicks the `undefined2` datatype from `pmdsky-debug`.
    '''
    

class Undefined4(Uint32_t):
    '''
    An undefined four-byte field. May not actually be a Uint32_t, but can be manipulated as such until more research is done on its actual nature.
    
    Mimicks the `undefined4` datatype from `pmdsky-debug`.
    '''
    



    

    