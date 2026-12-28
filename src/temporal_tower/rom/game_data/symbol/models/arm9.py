from __future__ import annotations

from temporal_tower.rom.game_data.symbol.provider import TTSymbolsProvider

from .classdef import BinarySymbolModel, NumberSymbol
from ....serialization import Uint8_t

class SymbolsArm9(BinarySymbolModel):
    
    misc_regular_text_speed: MiscRegularTextSpeed
    '''
    The text speed when the debug flag `DEBUG_FLAG_TEXT_SPEEDUP` is disabled.
    
    Default value: `1`
    '''
    
    def __internal__save_bytes_to_rom__(self, data: bytes):
        self.parent_rom.arm9 = data
    
    def __internal__get_bytes_from_rom__(self) -> bytes:
        # We get the arm9 binary instead, here
        return self.parent_rom.arm9
    
    
class MiscRegularTextSpeed(NumberSymbol[Uint8_t]):
    # I was wondering why I couldn't find this one in Ghidra– turns out, it's technically code, and doesn't have a label.
    # The value for text speed is stored in an immediate, but the first two bytes of its store instruction should technically still be modifiable by the program like a data symbol.
    # This'll serve as a good stress-test...
    
    # I'm silly, and forgot that inheriting this wouldn't keep its annotation from the parent class.
    # This paradigm is definitely due for a redesign, but I *really* don't want to do that just *as* I'm about to submit it, so I'm just gonna do this.
    # I'll definitely be redoing this at a later date.
    __internal__value__: Uint8_t
    
    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint8_t:
        return Uint8_t(1)
    
    
    
    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.arm9.data.REGULAR_TEXT_SPEED.address
   