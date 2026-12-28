from __future__ import annotations


from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Self, Mapping
from inspect import get_annotations

from ....utils.classes import SupportsKV, Pair        
from ..classdef import AutoSerializable
from .integer import RangedInteger, Uint32_t, Uint8_t, Uint16_t


@dataclass
class SerializableStructClass(AutoSerializable):
    '''
    A class that, when extended, will use any members of the extending class which themselves inherit `AutoSerializable` to automatically serialize/deserialize this object depending on its fields.
    
    Must implement the __eq__ 
    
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
    def get_serializable_fields(cls) -> Mapping[str, type[AutoSerializable]]:
        '''
        Returns a dictionary of all of this classes annotated fields that subclass `AutoSerializable`
        '''
        serializable_fields: dict[str, type[AutoSerializable]] = {}
        
        for field_name, kind in get_annotations(cls, eval_str=True).items():
            if issubclass(kind, AutoSerializable):
                serializable_fields[field_name] = kind
        
        return serializable_fields
    
    
    @classmethod
    def deserialize(cls, data: bytes, start: int = 0) -> Pair[Self, int]: # type: ignore
        self = cls()
        return self.populate_from_bytes(data, start)


    def populate_from_bytes(self, data: bytes, start_index: int = 0) -> Pair[Self, int]:
        '''
        Similar to `deserialize`, to be used to populate a pre-existing object with data from the given bytes object.
        '''
        current_index = start_index
        
        for class_field, datatype in self.get_serializable_fields().items():
            deserialized_object, bytes_consumed = datatype.deserialize(data, current_index)
            setattr(self, class_field, deserialized_object)
            current_index += bytes_consumed
        
        return Pair(self, start_index - current_index)
    
    
    
    def serialize(self) -> bytes:
        
        data = bytes()
        
        for class_field, datatype in self.__class__.get_serializable_fields().items():
            indv_data: AutoSerializable = getattr(self, class_field)
            data += indv_data.serialize()
            
        return data
    

    @abstractmethod
    def __eq__(self, value: object) -> bool: ...
    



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






