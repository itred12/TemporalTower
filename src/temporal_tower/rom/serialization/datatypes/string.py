from __future__ import annotations


from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, TypeVar, Self, Mapping, TYPE_CHECKING
from inspect import get_annotations

if TYPE_CHECKING:
    from _typeshed import ReadableBuffer

from skytemple_files.common.string_codec import PMD2_STR_ENCODER
from skytemple_files.common import string_codec

from ..classdef import AutoSerializable

from ....utils.functions import clamp
from ....utils.classes import SupportsKV, Pair        


    

class NullTerminatedString(AutoSerializable, str):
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
        
    