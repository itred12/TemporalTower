from __future__ import annotations
from abc import ABC, abstractmethod

from ..eos_rom import EoSROMView

from ...utils.functions import print_debug, to_byte_notation

from typing import Generic, TypeVar




class ProviderException(Exception):
    '''
    An exception in an AbstractPMD2Provider.
    '''
    message: str
    details: str
    provider: AbstractPMD2Provider
    
    def __init__(self, provider: AbstractPMD2Provider, message: str, details: str) -> None:
        super().__init__(message)
        self.provider = provider
        self.message = message
        self.details = details
        
    def __str__(self) -> str:
        return f"Provider Exception: {self.message}\n\tDetails: {self.details}"
    
    

class ModelException(Exception):
    '''
    An exception in an AbstractPMD2Model.
    '''
    message: str
    details: str
    provider: AbstractPMD2DataModel
    
    def __init__(self, provider: AbstractPMD2DataModel, message: str, details: str) -> None:
        super().__init__(message)
        self.provider = provider
        self.message = message
        self.details = details
        
    def __str__(self) -> str:
        return f"Model Exception: {self.message}\n\tDetails: {self.details}"
    


class AbstractPMD2Provider(ABC):
    '''
    An abstract class for obtaining some kind of data from the ROM and later saving the modified data to the ROM.
    '''

    parent_rom: EoSROMView


    def __init__(self, rom: EoSROMView) -> None:
        self.parent_rom = rom


    @abstractmethod
    def __internal__save_to_rom__(self):
        ...
        


    
    
P = TypeVar("P", bound=AbstractPMD2Provider)
class AbstractPMD2DataModel(ABC, Generic[P]):
    '''
    A model for constructing a Python object from a single binary data file of any given format.
    
    Meant for de/serializing the many files and their differing formats within the `data` folder of a PMD2 ROM.
    '''
    
    # Full disclosure - a research task:
    #   Some data, such as text strings, technically don't have any codebase-implied limit to its size, unlike monsters or talk groups or items.
    #   In theory, one could add an unlimited amount of text strings. 
    #   However, there's an imposed 512-MB limit on ROM sizes for the Nintendo DS (as in, there literally weren't any larger ROMs ever manufactured).
    #   My hypothesis is that this size limitation is a manufacturing limitation more than a software one– as in, while *hardware* may raise a hairy eyeball,
    #   running a ROM >512 MB in size in an emulator would work perfectly fine.
    #
    #   This hasn't been well-tested, though. I would like to know whether passing this limit would cause issues so I can implement some kind of check and
    #   warning for users of the tool as they approach this limit with added data (vanilla PMD2 is a 256 MB ROM, so an extra 256 MB exist for anything one
    #   wants).
    #
    #   How much data can one add to their ROM-hack before things begin to break down? Will things break down at all? 
    #   What does this mean for new, entirely custom objects? Save-data? Pokemon entries beyond the previously-thought maximum of 2048 with ExpandPokeList?
    #   
    #   So, some diagnostics sprinkled around the program for the sake of my curiosity.
    
    initial_size: int
    '''
    The initial size, in bytes, of the data being passed into the model.
    '''
    
    parent_provider: P
    parent_rom: EoSROMView
    
    
    def __init__(self, provider: P) -> None:
        self.parent_provider = provider
        self.parent_rom = provider.parent_rom
        data = self.__internal__get_bytes_from_rom__()
        self.initial_size = len(data)
        self.__internal__from_bytes__(data)
        
        
    
    def _save_to_rom_(self):
        new_data = self.__internal__to_bytes__()
        # See the biggol comment above `initial_size` for why I implemented this
        print_debug(f'''
                    DATA REPORT - {self.__class__.__name__} 
                    Initial size: {to_byte_notation(self.initial_size)} 
                    Data patched: {to_byte_notation(len(new_data) - self.initial_size)} 
                    New size: {to_byte_notation(len(new_data))}'''
        )
        self.__internal__save_bytes_to_rom__(new_data)
        
        
    
    @abstractmethod
    def __internal__get_bytes_from_rom__(self) -> bytes:
        '''
        Should handle obtaining the raw bytes used by the provider from the ROM.
        '''
        ...
        
    
    
    @abstractmethod
    def __internal__save_bytes_to_rom__(self, data: bytes):
        '''
        Should handle saving the result of `to_bytes` (given to the function as an argument, in part to avoid confusion with `to_bytes` and `__internal__to_bytes_`) to its proper position in the ROM.
        '''
        ...
        
    
    @abstractmethod
    def __internal__from_bytes__(self, data: bytes): 
        '''
        Should initialize this model from an arbitrary bytes object.
        '''
        ...
        
        
    @abstractmethod
    def __internal__to_bytes__(self) -> bytes:
        '''
        Should define any logic for serializing the perhaps-modified data back into bytes and saving it into the parent ROM object.
        '''
        ...
    
 
 
