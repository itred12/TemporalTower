from __future__ import annotations

from ndspy.rom import NintendoDSRom
from ndspy.code import Overlay

from os import PathLike, path

from ndspy.rom import NintendoDSRom

from skytemple_files.common.ppmdu_config.data import Pmd2Data
from skytemple_files.common.util import get_ppmdu_config_for_rom
from skytemple_files.common.impl_cfg import ImplementationType, change_implementation_type

from dataclasses import dataclass
from abc import ABC, abstractmethod

from .game_enums import LiteralPMD2Languages, LiteralPMD2Binaries
from ..utils.functions import print_fatal_error, to_byte_notation

# Some de/serializers in skytemple-files have RUST implementations that we'd like to use when possible, for the sake of speed
change_implementation_type(ImplementationType.NATIVE)



#! NOTE: Some imports are declared at the bottom of this file    



@dataclass
class EoSRomViewConfig:
    
    language: LiteralPMD2Languages
    '''
    The main language this ROM will use for strings of text, with anything that deals with strings of text– Pokémon, Item, Move names and descriptions, adding and removing strings, etc.
    '''
    
    def __init__(self, *, language: LiteralPMD2Languages) -> None:
        self.language = language
        
        

class EoSROMView(NintendoDSRom):
    '''    
    A sort of wrapper around a NintendoDSRom that has special methods specifically for interacting with PMDSky data.
    '''
    
    
    origin_file: str
    forbid_overwrite: bool
    '''
    Whether this ROM will allow saving onto the same file it was created from. 
    
    For the sake of this patcher, it would be hazardous for this to occur, so this defaults to false.
    '''
    
    ppmdu_config: Pmd2Data
    
    
    rom_config: EoSRomViewConfig
    
    
    strings_provider: TTStringsProvider
    '''
    Interacts with the game's text strings, and allows modifying existing strings and adding new ones.
    '''
    symbols_provider: TTSymbolsProvider
    '''
    Interacts with many arbitrary constant symbols within the game– player starting level, status effect duration, text speed, etc.
    '''
    
    
    
    
    
    
    def __init__(self, filepath: str, config: EoSRomViewConfig, *, forbid_overwrite: bool = True):
        
        with open(filepath, "rb") as rom_raw:
            super().__init__(rom_raw.read())
            
        self.origin_file = filepath
        self.forbid_overwrite = forbid_overwrite
        self.ppmdu_config = get_ppmdu_config_for_rom(self)
        self.rom_config = config
        self.overlays = PMD2DataBinaries(self)

        self.__internal__prepare_providers__()
        
    
    def __internal__prepare_providers__(self):
        '''
        Prepares all of the data-parsing classes that this class exposes.
        '''
        self.strings_provider = TTStringsProvider(self)
        self.symbols_provider = TTSymbolsProvider(self)

        self.loadArm9Overlays()
    
    
    def __internal__get_binary(self, binary: LiteralPMD2Binaries) -> bytes:
        if binary == LiteralPMD2Binaries.ARM9:
            return self.arm9
        else:
            return self.files[binary.value]
    
    
    def __internal__set_binary(self, binary: LiteralPMD2Binaries, data: bytes | bytearray) -> bytes:
        
        original_binary = self.__internal__get_binary(binary)
        if not len(original_binary) == len(data):
            
            error_message = f"Attempted to modify binary \"{binary.name}\" such that its size would change from {to_byte_notation(len(original_binary), -1)} to {to_byte_notation(len(data)), -1}, "
            difference = len(data) - len(original_binary)
            if difference > 0:
                error_message += f"amounting to a gain of {to_byte_notation(abs(difference), -1)}!"
            else:
                error_message += f"resulting to a loss of {to_byte_notation(abs(difference), -1)}!"
            
            raise ValueError(error_message)
        
        if binary == LiteralPMD2Binaries.ARM9:
            self.arm9 = data if type(data) == bytes else bytes(data)
        else:
            self.files[binary.value] = data if type(data) == bytes else bytes(data)

        
            
    #! -- -- -- -- -- --
    #! -- OVERRIDES   -- 
    #! -- -- -- -- -- --
            
    def save(self, *, updateDeviceCapacity: bool = False) -> bytes:
        # Save all providers
        # TODO: Use a similar __annotations__ trick to the one learned in serialization.py to iterate through the ROMView's providers dynamically
        self.strings_provider.__internal__save_to_rom__()
        self.symbols_provider.__internal__save_to_rom__()
        
        
        return super().save(updateDeviceCapacity=updateDeviceCapacity)
   

    def saveToFile(self, filePath: str | PathLike, *, updateDeviceCapacity: bool = False) -> None:
        if self.forbid_overwrite and path.samefile(filePath, self.origin_file):
            raise FileExistsError("Warning!! Patched ROM attempted to save over itself while forbid_overwrite was set. Save was aborted.")
       
        return super().saveToFile(filePath, updateDeviceCapacity=updateDeviceCapacity)


#! These imports must remain below the above class to avoid cyclical import nonsense

from .game_data.string.provider import TTStringsProvider
from .game_data.symbol.provider import TTSymbolsProvider
from .overlay import PMD2DataBinaries
