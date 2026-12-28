from __future__ import annotations

from .classdef import BinarySymbolModel, NumberSymbol, NumberRangeSymbol, ConstrainedNumberSymbol, ConstrainedNumberRangeSymbol
from ....serialization import Uint32_t, Uint16_t
from ...classdef import AbstractPMD2DataModel

class SymbolsOverlay10(BinarySymbolModel):
    
    OVERLAY_ID = 10
    
    status_bad_poison_damage_cooldown: StatusBadPoisonDamageCooldown
    '''
    The interval, in turns, between each damage tick of the "Badly Poisoned" status effect.
    
    Default value: `5`
    '''
    
    move_waterfall_cringe_change: MoveWaterfallCringeChance
    '''
    The chance of the move **Waterfall** inflicting the "Cringe" status effect, as a percentage from 0 to 100.
    
    Note: this chance is doubled by the Serene Grace ability!
    
    Default value: `30`
    '''
    
    move_aurorabeam_lower_attack_chance: MoveAuroraBeamLowerAttackChance
    '''
    The chance of the move **Aurora Beam** lowering the target's attack stat by one stage, as a percentage from 0 to 100.
    
    Note: this chance is doubled by the Serene Grace ability!
    
    Default value: `60`
    '''
    
    move_irontail_lower_defense_chance: MoveIronTailLowerDefenseChance
    '''
    The chance of the move **Iron Tail** lowering the target's defense stat by one stage, as a percentage from 0 to 100.
    
    Note: this chance is doubled by the Serene Grace ability!
    
    Default value: `30`
    '''
    
    move_twineedle_poison_chance: MoveTwineedlePoisonChance
    '''
    The chance of the move **Twineedle** poisoning the target, as a percentage from 0 to 100.
    
    Note: this chance is doubled by the Serene Grace ability!
    
    Default value: `20`
    '''
    
    move_extrasensory_hyperfang_boneclub_cringe_chance: MoveExtrasensoryAndOthersCringeChance
    '''
    The chance of the move **Extrasensory**, **Hyper Fang**, and **Bone Club** inflicting the "Cringe" status effect, as a percentage from 0 to 100.
    
    Note: this chance is doubled by the Serene Grace ability!
    
    Default value: `10` 
    '''
    
    
    
    
    item_orenberry_damage_on_consumed: ItemOrenBerryConsumedDamage
    '''
    The amount of damage dealt by consuming the "Oren Berry" lookalike item.
    
    Default value: `10`
    '''
    
    
    
    
    
    
    
    
    
    
class StatusBadPoisonDamageCooldown(NumberSymbol[Uint16_t]):

    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint16_t:
        # Default value: uint16_t : { 5 }
        return Uint16_t(5)
    
    __internal__value__: Uint16_t
    
    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.overlay10.data.BAD_POISON_DAMAGE_COOLDOWN.address

    


class MoveWaterfallCringeChance(ConstrainedNumberSymbol[Uint16_t]):
    
    LOWER_RANGE = 0
    UPPER_RANGE = 100
    
    __internal__value__: Uint16_t

    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint16_t:
        # Default value: uint16_t : { 30 }
        return Uint16_t(30)

    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.overlay10.data.WATERFALL_CRINGE_CHANCE.address




class MoveAuroraBeamLowerAttackChance(ConstrainedNumberSymbol[Uint16_t]):
    
    LOWER_RANGE = 0
    UPPER_RANGE = 100

    __internal__value__: Uint16_t

    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint16_t:
        # Default value: uint16_t : { 60 }
        return Uint16_t(60)

    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.overlay10.data.AURORA_BEAM_LOWER_ATTACK_CHANCE.address



class MoveIronTailLowerDefenseChance(ConstrainedNumberSymbol[Uint16_t]):
    
    LOWER_RANGE = 0
    UPPER_RANGE = 100
    
    __internal__value__: Uint16_t

    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint16_t:
        # Default value: uint16_t : { 30 }
        return Uint16_t(30)

    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.overlay10.data.IRON_TAIL_LOWER_DEFENSE_CHANCE.address



class MoveTwineedlePoisonChance(ConstrainedNumberSymbol[Uint16_t]):
    
    LOWER_RANGE = 0
    UPPER_RANGE = 100
    
    __internal__value__: Uint16_t

    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint16_t:
        # Default value: uint16_t : { 20 }
        return Uint16_t(20)

    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.overlay10.data.TWINEEDLE_POISON_CHANCE.address




class MoveExtrasensoryAndOthersCringeChance(ConstrainedNumberSymbol[Uint16_t]):
    
    LOWER_RANGE = 0
    UPPER_RANGE = 100
    
    __internal__value__: Uint16_t

    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint16_t:
        # Default value: uint16_t : { 10 }
        return Uint16_t(10)

    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.overlay10.data.EXTRASENSORY_CRINGE_CHANCE.address






class ItemOrenBerryConsumedDamage(ConstrainedNumberSymbol[Uint16_t]):
    
    LOWER_RANGE = 0
    UPPER_RANGE = 100
    
    __internal__value__: Uint16_t

    @classmethod
    def __internal__get_symbol_expected_value__(cls) -> Uint16_t:
        # Default value: uint16_t : { 10 }
        return Uint16_t(10)

    @property
    def __address__(self) -> int:
        return self.parent_provider.__internal__symbols_list__.overlay10.data.OREN_BERRY_DAMAGE.address




    