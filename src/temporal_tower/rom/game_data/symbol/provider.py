from __future__ import annotations

from ...eos_rom import EoSROMView

from abc import ABC, abstractmethod
from dataclasses import dataclass

from ..classdef import AbstractPMD2Provider
from ...serialization.datatypes.integer import Uint8_t, Uint16_t, Uint32_t, Int8_t, Int16_t, Int32_t
from ...serialization.datatypes.misc import AutoSerializable

from ...game_enums import LiteralPMD2Binaries

from pmdsky_debug_py.protocol import AllSymbolsProtocol

from ....utils.classes import SupportsKV
from ....utils.functions import print_debug

from typing import TypeVar, Generic, cast


@dataclass
class TTSymbolsProvider(AbstractPMD2Provider):
    '''
    A provider for the many arbitrary hard-coded constants within the game that don't quite all fit under one category.
    
    This includes the hero and partner's starting level, the default team name, text speed, the damage delay on certain status effects, and many, many more.
    '''
    
    # TODO: default values for symbols, warn on unexpected value (in case a patch moves/overwrites a symbol on its own)
    __internal__symbols_list__: AllSymbolsProtocol
    __internal__cached_symbol_changes__: dict[LiteralPMD2Binaries, list[ArbitarySymbol]]
    
    parent_rom: EoSROMView
    
    symbols_arm9: SymbolsArm9
    symbols_overlay10: SymbolsOverlay10
        
        
    

    
    def __init__(self, rom: EoSROMView) -> None:
        
        self.parent_rom = rom
        
        # This *is* the right type, I checked. I'm uncertain as to why it's typed as unknown on-import? Seems to be an export error in the source of pmdsky_debug_py.
        self.__internal__symbols_list__ = rom.ppmdu_config.bin_sections
        self.__internal__cached_symbol_changes__ = dict.fromkeys(LiteralPMD2Binaries._member_map_.values()) # type: ignore
        
        
        self.symbols_arm9 = SymbolsArm9(self)
        self.symbols_overlay10 = SymbolsOverlay10(self)
        
        
    
    def __internal__save_to_rom__(self):
        
        print_debug("Saving symbols to ROM...")
        
        
        self.symbols_arm9._save_to_rom_()
        self.symbols_overlay10._save_to_rom_()
        

    def __internal__stage_symbol_changes(self, symbol: ArbitarySymbol):
        changes_for_overlay = self.__internal__cached_symbol_changes__.get(symbol.TARGET_BINARY, [])
        changes_for_overlay.append(symbol)
        
        
        
        
        
        
        
    
#! Similar to EOSROM, these unfortunately have to be below the above class to avoid cyclical import nonsense.
from .models.classdef import ArbitarySymbol
from .models.arm9 import SymbolsArm9
from .models.overlay10 import SymbolsOverlay10
        
    

    