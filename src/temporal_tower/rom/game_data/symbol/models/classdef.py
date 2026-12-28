from __future__ import annotations

from typing import Any, TypeVar, Generic, Container
from inspect import get_annotations

from abc import ABC, abstractmethod
from pmdsky_debug_py.protocol import AllSymbolsProtocol

from ..provider import TTSymbolsProvider
from ...classdef import AbstractPMD2DataModel
from ....game_enums import LiteralPMD2Binaries
from ....serialization.datatypes.integer import Uint32_t, RangedInteger
from ....serialization.datatypes.misc import SerializableStructClass
from ....serialization.classdef import AutoSerializable
from .....utils.functions import is_in_range, clamp, print_warning
from .....utils.classes import Pair


class BinarySymbolModel(AbstractPMD2DataModel[TTSymbolsProvider]):
    OVERLAY_ID: int
    
    
    def __internal__create_symbol_instances__(self):
        for propertyname, kind in get_annotations(self.__class__, eval_str=True).items():
            
            if issubclass(kind, ArbitarySymbol):
                
                setattr(self, propertyname, kind(self.parent_provider))
                
        
    def __init__(self, provider: TTSymbolsProvider) -> None:
        self.parent_provider = provider
        self.parent_rom = provider.parent_rom
        self.__internal__create_symbol_instances__()
        super().__init__(provider)
        
    
    def __internal__from_bytes__(self, data: bytes):
        
        
        for propertyname, kind in get_annotations(self.__class__, eval_str=True).items():
            
            if issubclass(kind, ArbitarySymbol):
                symbol: ArbitarySymbol = getattr(self, propertyname)
                symbol.__internal__load_symbol_value__(data)
                
                
                # As mentioned below, in ArbitrarySymbol:
                #
                # If the symbol isn't as expected from the ROM, something else must have patched it beforehand.
                # This could be harmless, like a patch to change the symbols value, like we're doing,
                # or it could be *incredibly dangerous*, if a patch were to move data around to make room for code, 
                # and our symbol is now code instead of data
                #
                # there's no way to check for either one, so we just check if it's patched at all and warn the user.
                # at very irrecoverably worst, as mentioned before, 
                # the nature of this program means that the user can simply remove the line modifying this symbol and re-patch their ROM.
                # No harm done.
                
                if symbol.value != symbol.__internal__get_symbol_expected_value__():
                    # Honestly I'd like to only print this if the symbol goes to be modified for the first time and such a check fails,
                    # but that would be unwieldy to set up right now, so I'll do that another time.
                    #
                    # There aren't many known community-made patches that do something like this, anyways.
                    print_warning(f'''Symbol {symbol.__class__.__name__} is not its expected value from the ROM!
                                  
                                  Actual initial value: {symbol.value}
                                  Expected initial value: {symbol.__internal__get_symbol_expected_value__()}
                                  
                                  It can still be modified by a TimeGearPatch, but one should use caution when doing so!
                                  If the actual value is wildly nonsensical for what it feels like this symbol should be, then its highly likely that this no longer a symbol, and may instead be code placed here by a patch!
                                  If this is the case, this symbol should be left as it is! Modifying it from here may be EXTREMELY HAZARDOUS if you don't know what you're doing!
                                  
                                  Here be dragons!
                                  ''')
                    
                
        
    def __internal__save_bytes_to_rom__(self, data: bytes):
        self.parent_rom.files[self.OVERLAY_ID] = data
    
    def __internal__get_bytes_from_rom__(self) -> bytes:
        # rom.files is a dictionary of int to overlays as bytes, and can be written to by setting a given entry to the corrosponding bytes modified
        return self.parent_rom.files[self.OVERLAY_ID]
        
    
    def __internal__to_bytes__(self) -> bytes:
        # Make a mutable version of the overlay bytes and serialize each symbol present in the model
        # the order of this doesn't matter, for once, since we know for a fact that every symbol modifies the data without changing its size.
        # At least, it should. If it *does* modify the data's size, we're in big trouble. 
        # But, again, nothing a fix and a re-patch can't solve.
        mutable_overlay = bytearray(self.__internal__get_bytes_from_rom__())
        
        for propertyname, kind in get_annotations(self.__class__, eval_str=True).items():
            if issubclass(kind, ArbitarySymbol):
                symbol: ArbitarySymbol = getattr(self, propertyname)
                if symbol.changed_from_initial:
                    symbol.__internal__save_symbol_value__(mutable_overlay)
                
        return bytes(mutable_overlay)
        


A = TypeVar("A", bound=AutoSerializable)
class ArbitarySymbol(SerializableStructClass, ABC, Generic[A]):

    TARGET_BINARY: LiteralPMD2Binaries
    
    def __init__(self, parent: TTSymbolsProvider) -> None:
        self.parent_provider = parent
        self.__internal__changed_from_initial__ = False
    
    
    def __get__(self, instance: TTSymbolsProvider, owner):
        address = self.get_address_from_rom_symlist(instance.__internal__symbols_list__)
        
        
    
    __internal__changed_from_initial__: bool
    
    @property
    def changed_from_initial(self) -> bool:
        return self.__internal__changed_from_initial__
    
    
    @abstractmethod
    def read_symbol_from_address(self, address: int) -> A:
        '''

        '''
        ...
        
   
    
    @abstractmethod
    def get_address_from_rom_symlist(self, symbol_list: AllSymbolsProtocol) -> int: 
        '''
        Picks out the address of this symbol from the passed symbols list.
        
        This must be done this way since the symbol list is dynamic depending on the ROM version.
        '''
        ...
        
        
        
     

    @classmethod
    @abstractmethod
    def __internal__get_symbol_expected_value__(cls) -> A | Container[A]:
        '''
        Returns whether the symbol's current value is the "expected" value, as it would be if the ROM were unpatched.
        '''
        #  It's possible a symbol may have already been modified by another source (i.e., directly in Skytemple),
        # but it's also possible that certain symbols have been changed or moved around to some degree by an ASM patch, and what exists at this address is actually now code, instead of data.
        #  
        # Overwriting that code with the contents of this symbol would be Really, Really, Really Bad:tm:,
        # but there's no real way for me to differentiate whether or not a given address contains code or data (kindof the whole difficulty of old architectures like this).
        #              
        # The best I can do is simply print a warning of some kind if a symbol isn't its expected default value. 
        # If the user is only using TemporalTower with an unmodified input ROM, then this will always be the case. 
        # But if they're using a ROM modified in Skytemple, this symbol could be different for any reason– even harmlessly so (still being data but just a different value).
        #
        # This is actually a part of the point of the patcher– if it turns out this symbol *is* code, by some patch the user had no way of knowing about,
        # in Skytemple, this is one of those harrowing lose scenarios where your ROM may be corrupt in any kind of way that would be super hard, if not entirely impossible to recover.
        #
        # Here in this patcher, though, you can just... Reapply your patch, after removing the line modifying that symbol. Because the input ROM is preserved and never written to, no harm is actually done!
        ...
    
    
    def __internal__load_symbol_value__(self, target_binary: bytes): 
        '''
        Loads the symbol's value from the ROM.
        '''
        self.deserialize_existing(target_binary, self.__address__)
    
    
    
    def __internal__save_symbol_value__(self, target_binary: bytearray): 
        '''
        Saves the symbol's value to the ROM. 
        '''
        self.serialize_write(target_binary, self.__address__)
        
        
        
    def __internal__assert_valid_value__(self): 
        '''
        Should perform an assertion on the symbol's value. Not all symbols will need this.
        '''
        pass
    

        
    
    
N = TypeVar("N", bound=RangedInteger)
class NumberSymbol(ArbitarySymbol[N], AutoSerializableStaticSized):
    
    __internal__value__: N
   
    
    @property
    def value(self) -> N:
        return self.__internal__value__
    
    
    @value.setter
    def value(self, new_value: N):
        
        if self.__internal__value__ != new_value:
            
            self.__internal__changed_from_initial__ = True
            self.__internal__value__ = new_value
            
            self.__internal__assert_valid_value__()
    
    
    

class ConstrainedNumberSymbol(NumberSymbol[N]):
    
    LOWER_RANGE: int
    '''
    The lower constraint for this symbol's value (inclusive).
    '''
    UPPER_RANGE: int
    '''
    The upper constraint for this symbol's value (inclusive).
    '''
    
    def __internal__assert_valid_value__(self):
        if not is_in_range(self.__internal__value__, self.__class__.LOWER_RANGE, self.__class__.UPPER_RANGE):
            raise ValueError(f"Symbol \"{self.__class__.__name__}\" was set to ( {self.__internal__value__} ), which falls outside of the allowed interval [{self.__class__.LOWER_RANGE}, {self.__class__.UPPER_RANGE}] (inclusive).")
        
        

class NumberRangeSymbol(ArbitarySymbol[N], AutoSerializableStaticSized):
    
    __internal__value_lower: N
    __internal__value_upper: N
    
    
    @classmethod
    @abstractmethod
    def __internal__get_symbol_expected_value__(cls) -> Pair[N, N]:
        ...
    
        
        
    def __internal__assert_valid_value__(self):
        if self.__internal__value_lower > self.__internal__value_upper:
            raise ValueError(f"Symbol \"{self.__class__.__name__}\" had its lower range ( {self.lower} ), set to be greater than its upper range ( {self.upper} )! This could cause unintended behavior and/or a game crash!")
        if self.__internal__value_upper < self.__internal__value_lower:
            raise ValueError(f"Symbol \"{self.__class__.__name__}\" had its upper range ( {self.upper} ), set to be less than its lower range ( {self.lower} )! This could cause unintended behavior and/or a game crash!")
        
        
    
    @property
    def value(self) -> Pair[N, N]:
        '''
        The full range of this symbol.
        '''
        return Pair(self.lower, self.upper)
    
    
    @value.setter
    def value(self, lower_value: N, upper_value: N):
        
        if self.__internal__value_lower != lower_value or self.__internal__value_upper != upper_value:
            self.__internal__changed_from_initial__ = True
            
        self.__internal__value_lower = lower_value
        self.__internal__value_upper = upper_value
        # We do it this way so a user can set the symbol to a range such that the new lower range doesn't have to be within the old upper range for it to succeed, and vice-versa
        self.__internal__assert_valid_value__()
        
    
    @property
    def lower(self) -> N:
        '''
        The lower value of this symbol's range.
        '''
        return self.__internal__value_lower
    
    
    @property
    def upper(self) -> N:
        '''
        The upper value of this symbol's range.
        '''
        return self.__internal__value_upper
    
    
    @lower.setter
    def lower(self, new_value: N):

        if self.__internal__value_lower != new_value:
            self.__internal__changed_from_initial__ = True
            self.__internal__value_lower = new_value
            
        self.__internal__assert_valid_value__()
            
            
    @upper.setter
    def upper(self, new_value: N):
        if self.__internal__value_upper != new_value:
            self.__internal__changed_from_initial__ = True
            self.__internal__value_upper = new_value
            
        self.__internal__assert_valid_value__()
        
        
        
        
class ConstrainedNumberRangeSymbol(NumberRangeSymbol[N], AutoSerializableStaticSized):
    
    
    LOWER_RANGE: int
    '''
    The lower constraint for this symbol's value (inclusive).
    '''
    UPPER_RANGE: int
    '''
    The upper constraint for this symbol's value (inclusive).
    '''
    
    
    def __internal__assert_valid_value__(self):
        
        if not is_in_range(self.__internal__value_lower, self.__class__.LOWER_RANGE, self.__class__.UPPER_RANGE):
            raise ValueError(f"Symbol \"{self.__class__.__name__}\" had its lower range set to ( {self.__internal__value_lower} ), which falls outside of the allowed interval [{self.__class__.LOWER_RANGE}, {self.__class__.UPPER_RANGE}] (inclusive).")
        
        if not is_in_range(self.__internal__value_upper, self.__class__.LOWER_RANGE, self.__class__.UPPER_RANGE):
            raise ValueError(f"Symbol \"{self.__class__.__name__}\" had its upper range set to ( {self.__internal__value_upper} ), which falls outside of the allowed interval [{self.__class__.LOWER_RANGE}, {self.__class__.UPPER_RANGE}] (inclusive).")
        
        super().__internal__assert_valid_value__()
    