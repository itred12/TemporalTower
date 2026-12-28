from __future__ import annotations


from abc import ABC, abstractmethod
from typing import Any, TypeVar, Generic, Self, override, Mapping, TYPE_CHECKING
if TYPE_CHECKING:
    from _typeshed import ReadableBuffer

from inspect import get_annotations

from skytemple_files.common.string_codec import PMD2_STR_ENCODER
from skytemple_files.common import string_codec


from dataclasses import dataclass

from ...utils.functions import clamp
from ...utils.classes import SupportsKV, Pair

string_codec.init()




class AutoSerializable(ABC):
    '''
    A datatype that supports serializing itself to and from bytes.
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
        
    
    def serialize_write(self, data: bytearray, position: int):
        '''
        Takes the instances value and serializes it into bytes, before writing those bytes into the bytearray given.

        # NOTE: THIS MODIFIES THE INPUT BYTES OBJECT. USE OR DON'T USE ACCORDINGLY.
        '''
        object_data = self.serialize()
        data[position : position + len(object_data)] = object_data
        
        
     
    
    


        

class MemIterator:

    __data__: bytes 
    __cursor__: int

    @property
    def cursor(self) -> int:
        return self.__cursor__

    def __init__(self, data: bytes, *, cursor_start: int = 0) -> None:
        self.__data__ = data
        self.__cursor__ = cursor_start


    def feed(self, classtype: AutoSerializable) -> AutoSerializable:
        object_constructed, bytes_consumed = classtype.deserialize(self.__data__, self.__cursor__)
        self.__cursor__ += bytes_consumed
        return object_constructed