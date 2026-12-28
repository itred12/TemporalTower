from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TypeVar, Generic


from ..rom.eos_rom import EoSROMView
from ..rom.game_data.classdef import AbstractPMD2Provider
from ..utils.classes import Pair



class SubpatchException(Exception):
    '''
    An exception in an AbstractPMD2DataProvider.
    '''
    message: str
    details: str
    provider: AbstractTTSubpatcher
    
    def __init__(self, provider: AbstractTTSubpatcher, message: str, details: str) -> None:
        super().__init__(message)
        self.provider = provider
        self.message = message
        self.details = details
        
    def __str__(self) -> str:
        return f"Subpatch Exception: {self.message}\n\tDetails: {self.details}"
    
    
T = TypeVar("T", bound=AbstractPMD2Provider)
class AbstractTTSubpatcher(ABC, Generic[T]):
    
    parent: EoSROMView
    
    
    @abstractmethod
    def __internal_get_provider_from_rom__(self, parent: EoSROMView) -> T:
        '''
        Performs any actions needed to fetch the proper provider from the ROM and/or prepare it for use.
        
        Should throw SubpatchException if anything goes wrong with this process.
        '''
        ...
        
    
    
    
    @abstractmethod
    def apply(self, provider: T):
        '''
        This applies the patch, and is where any code that you want to execute on your input ROM's data should be placed.
        
        A given `apply` implementation can use any methods implemented in the DataGenerator it extends.
        
        YOU! THE USER! YES, YOU! THIS IS WHERE YOU PUT YOUR IMPLEMENTATION!!
        '''
        ...
        
        
        
    