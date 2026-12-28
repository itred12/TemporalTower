from __future__ import annotations

from abc import ABC, abstractmethod

from os import path

from ndspy.rom import NintendoDSRom

from .subpatch_generator.classdef import AbstractTTSubpatcher, SubpatchException
from .utils.functions import print_fatal_error, print_debug, print_info

from .rom.eos_rom import EoSROMView, EoSRomViewConfig


# TODO: Strict order of when one subpatcher is applied after another


class TimeGearPatch(ABC):
    '''
    A user-implemented class that defines a freeform Python patch for PMD2.
    
    To use the program, create a new class inheriting this one, and implement the `register` method!
    '''
    
    rom: EoSROMView
    __providers__: list[AbstractTTSubpatcher]
    
    
    
    @abstractmethod
    def register(self):
        '''
        Registers patch providers
        '''
        ...

    
    
    def __init__(self, input_rom_path: str, output_rom_path: str, further_config: EoSRomViewConfig):
        self.__providers__ = []
        
        if not path.isfile(input_rom_path):
            print_fatal_error(f"Input ROM path [ {input_rom_path} ] does not exist!")
            
        if not output_rom_path.endswith(".nds"):
            print_fatal_error(f"Input ROM is not a Nintendo DS rom (does not end with the .nds file extension)!")
            
        print_info("Preparing EOSROM class...")
        self.rom = EoSROMView(input_rom_path, further_config)
        
        print_info("Registering patch providers...")
        self.register()
        
        print_info("Applying patches...")
        index = 0
        for patcher in self.__providers__:
            index += 1
            print_info(f"Applying patches - {index}/{len(self.__providers__)}: {patcher.__class__.__name__}")
            try:
                patcher.apply(patcher.__internal_get_provider_from_rom__(self.rom))
            except SubpatchException as e:
                print_fatal_error("A patcher failed to apply, and the program must exit.\n" 
                                  + f"{e.provider}: {str(e)}")
            
        
        print_info("Saving changes...")
        
            
        self.rom.saveToFile(output_rom_path)
        print_info(f"Success! Patched ROM can be found at [ {output_rom_path} ]")
        
        
        
    def add_provider(self, provider: AbstractTTSubpatcher):
        self.__providers__.append(provider)