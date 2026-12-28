from __future__ import annotations
from typing import Any, Generator, TypeAlias

from skytemple_files.common.ppmdu_config.data import Pmd2Language, Pmd2StringBlock

from ....utils.functions import dual_index_list, assert_range
from ...eos_rom import EoSROMView
from ...serialization import NullTerminatedString
from ...game_enums import PMD2StringBlocks, _LiteralPMD2StringBlocksEU, _LiteralPMD2StringBlocksJP, _LiteralPMD2StringBlocksNA

from ..classdef import AbstractPMD2Provider, ProviderException

from .model import StrModel

__all__ = ['literalpmd2stringblock', "TTStringsProvider"]

literalpmd2stringblock: TypeAlias = _LiteralPMD2StringBlocksEU | _LiteralPMD2StringBlocksNA | _LiteralPMD2StringBlocksJP



class TTStringsProvider(AbstractPMD2Provider):
    '''
    The provider for the game's text strings, which implements various methods for interacting with its corrosponding StrModel.
    '''


    __internal__string_block_name_to_data__: dict[str, Pmd2StringBlock]

    __internal__strings_list__: list[NullTerminatedString]
    
    __internal__strings_new__: list[NullTerminatedString]
    __internal__strings_modified__: dict[int, NullTerminatedString]
    
    __internal__str_model__: StrModel
    
    @property
    def model_language(self): 
        return self.__internal__str_model__.model_language
    
    string_blocks = PMD2StringBlocks
    '''
    Literal names of all of the string blocks for any of the three PMD2 editions. 
    
    Can be used for convenience in any method that requires a string block.
    '''
    
    
    
    def __internal__save_to_rom__(self):
        
        # First, collapse the new strings and modified strings:
        
        self.__internal__strings_list__.extend(self.__internal__strings_new__)
        for index, contents in self.__internal__strings_modified__.items():
            self.__internal__strings_list__[index] = contents
            
        # Then we can just let the model do its thing from there
        self.__internal__str_model__._save_to_rom_()
        
    
    def __init__(self, rom: EoSROMView) -> None:
        
        self.parent_rom = rom
        
        # Check to make sure the language set in the ROM settings is valid for text strings
        found_language: Pmd2Language | None = None
        for language in rom.ppmdu_config.string_index_data.languages:
            if language.locale == rom.rom_config.language:
                found_language = language
        
        
        # Abort if we fail to find a language
        if found_language == None:
            raise ProviderException(
                self,
                f"language {rom.rom_config.language} is not supported for this ROM region.",
                f"Expected game region to be one of [{", ".join(rom.rom_config.language.valid_regions)}], but region is {rom.ppmdu_config.game_region}!"
            )
        
        # Initialize the model
        self.__internal__str_model__ = StrModel(self, found_language)
        self.__internal__strings_list__ = self.__internal__str_model__.strings
        
        # Get a few more things
        self.__internal__string_block_name_to_data__ = rom.ppmdu_config.string_index_data.string_blocks
        self.__internal__strings_new__ = []
        self.__internal__strings_modified__ = {}
        
        super().__init__(rom)
    
        
  
    
    def __internal__validate_string_id__(self, id: int) -> bool:
        '''
        Utility method. Returns whether the given id is potentially a valid string ID.
        '''
        # String IDs are technically index-1, so <= the length of all strings rather than <
        if id != 0 and abs(id) <= len(self):
            return True
        else:
            return False
        
        
        
    def _assert_string_id_(self, id: int):
        '''
        Utility method. Similar to `_is_valid_starting_id`, but will throw `IndexError` if it isn't.
        '''
        
        if not self.__internal__validate_string_id__(id):
            raise IndexError(f"String ID {id} is not within the valid interval of string IDs [1, {len(self)}] (with negative indexing supported)!")
        
    
            
    def _int_to_string_id_(self, id) -> int:
        '''
        Utility method. Bounds-checks and wraps a string ID as to make an input string ID for the index-1 strings within the ROM corrospond to the internal index-0 strings here.
        '''
        
        self._assert_string_id_(id)
        
        # The strings list is index-1 by the game, but index-0 here.
        # If we're negative indexing, -1 is already the end of the list, and mod(index, list_length) will return the ending index of the list as expected
        # If we're indexing normally, however, we subtract 1 to make it line up to the expected string ID (with an option to not do this, if the ID is corrected manually)
        if id < 0:
            return id % len(self)
        else:
            return id - 1 
        
    



    def _assert_string_block(self, block_name: str | literalpmd2stringblock):
        if not block_name in self.__internal__string_block_name_to_data__:
            raise ValueError(f"Could not find string block of name {block_name}!")



    def _as_string_block(self, block_name: str | literalpmd2stringblock) -> Pmd2StringBlock:
        '''
        If the given `block_name` corrosponds to a valid string block, will return that Pmd2StringBlock object.
        '''
        self._assert_string_block(block_name)
        return self.__internal__string_block_name_to_data__[block_name]



    def string_from_id(self, id: int):
        '''
        Returns the string at the given ID.
        '''
        id = self._int_to_string_id_(id)
        # String IDs are index-1, but lists in Python are index-0, so it's a pain...
        
        if id in self.__internal__strings_modified__:
            return self.__internal__strings_modified__[id]
        
        return dual_index_list(self.__internal__strings_list__, self.__internal__strings_new__, id)
        



    def string_from_block(self, block_name: str | literalpmd2stringblock, index: int):
        '''
        Returns the string at the given index within a string block.
        '''
        block = self._as_string_block(block_name)
        # The intervals specified for a string block is <exclusive, inclusive>
        assert_range(block.begin + 1 + index, block.begin + 1, block.end, ProviderException(self, f"Block {block_name} was indexed out of bounds!", f"Id {id} falls out of the bounds of string block {block_name}, which is [0, {block.end - block.begin - 1}] !" ))
        return self.string_from_id(block.begin + 1 + index)



    def append_string(self, contents: str) -> int:
        '''
        Add a new string to the end of the strings list, returning the new total length of the strings list.
        '''
        self.__internal__strings_new__.append(NullTerminatedString(contents))
        return len(self)
    
    

    def modify_string_at_id(self, id: int, contents: str) -> str:
        '''
        Modify the string at the given ID (provided the ID is of an existing string), and get its former contents.
        '''
        original = self.string_from_id(id)
        index = self._int_to_string_id_(id)
        self.__internal__strings_modified__[index] = NullTerminatedString(contents)
        return original
    


    def modify_string_at_block(self, block_name: str | literalpmd2stringblock, index: int, contents: str) -> str:
        '''
        Similar to `modify_string_at_id`, but goes from the start of the given string block instead.
        '''
        block = self._as_string_block(block_name)
        return self.modify_string_at_id(block.begin + index + 1, contents)



    def iterate_block(self, block_name: str | literalpmd2stringblock) -> Generator[tuple[int, NullTerminatedString], Any]:
        '''
        Returns an iterator over all of the strings within a given block.
        '''
        block = self._as_string_block(block_name)

        for index in range(block.begin + 1, block.end + 1):
            yield index, self.string_from_id(index)

    
    def iterate_strings(self) -> Generator[tuple[int, NullTerminatedString], Any]:
        '''
        Returns an iterator over all of the strings in the ROM.
        
        Be warned, there are a LOT of strings.
        '''
        for index in range(1, len(self)):
            yield index, self.string_from_id(index)


            
        
    def __len__(self):
        return len(self.__internal__strings_list__) + len(self.__internal__strings_new__)
    


        
