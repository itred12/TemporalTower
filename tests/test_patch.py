from __future__ import annotations
from temporal_tower.patcher import TimeGearPatch



from temporal_tower.rom.game_enums import LiteralPMD2Languages
from temporal_tower.rom.eos_rom import EoSROMView, EoSRomViewConfig


from temporal_tower.rom.game_data.symbol.provider import TTSymbolsProvider
from temporal_tower.subpatch_generator.strings_subpatcher import TTStringsSubpatcher
from temporal_tower.subpatch_generator.game_constants_subpatcher import TTGameConstantsSubpatcher
from temporal_tower.rom.serialization import Uint8_t, Uint16_t

class SamplePatcher(TimeGearPatch):
    
    def register(self):
        self.add_provider(SampleStringsSubpatcher())
        self.add_provider(SampleSymbolsSubpatcher())
        

class SampleStringsSubpatcher(TTStringsSubpatcher):
    
    def apply(self, provider):
        
        print(provider.string_from_id(3588))
        # "You've reached a destination floor!"
        
        print(provider.string_from_block("Move Feedback (Primary)", 0))
        # "[string:0] used [move:0]!"
        
        for string in provider.iterate_block("Weather Names"):
            print(string)    
        # "Clear"
        # "Sunny"
        # "Sandstorm"
        # "Cloudy"
        # "Rain"
        # "Hail"
        # "Fog"
        # "Snow"
        
        # Modifying a random string
        provider.modify_string_at_id(1, "WOOOOOO YEAH BABY THAT'S WHAT I'VE BEEN WAITING FOR, THAT'S WHAT IT'S ALL ABOUT, WOOHOOOO")
        
        # Modifying the default team and player names
        provider.modify_string_at_block("Default Team Names", 0, "Kalimba") # Player name
        provider.modify_string_at_block("Default Team Names", 1, "Lazuli") # Partner name
        provider.modify_string_at_block("Default Team Names", 2, "TemporalTower") # Team name
        

class SampleSymbolsSubpatcher(TTGameConstantsSubpatcher):
    
    def apply(self, provider: TTSymbolsProvider):
        
        # Set the default text speed to be a bit quicker...
        provider.symbols_arm9.misc_regular_text_speed.value = Uint8_t(2)
        
        # Maybe we want Oren Berries to deal more damage to the player
        provider.symbols_overlay10.item_orenberry_damage_on_consumed.value = Uint16_t(20)
        
        # And tweak the stats of some moves while we're at it
        provider.symbols_overlay10.move_irontail_lower_defense_chance.value = Uint16_t(20)
        provider.symbols_overlay10.move_twineedle_poison_chance.value = Uint16_t(5)
        provider.symbols_overlay10.status_bad_poison_damage_cooldown.value = Uint16_t(1)
        
        
        
      

SamplePatcher(
    input_rom_path="./data/unmodified_vanilla.nds", 
    output_rom_path="./output/vanilla_patched.nds",
    further_config=EoSRomViewConfig(language=LiteralPMD2Languages.ENGLISH)
)