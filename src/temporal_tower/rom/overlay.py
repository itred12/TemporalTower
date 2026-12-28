from __future__ import annotations

from warnings import deprecated

from .eos_rom import EoSROMView
from ..utils.functions import print_warning

class MutableOverlayDescriptor:
    '''
    A descriptor class that obtains a bytearray representing an overlay from the ROM.

    ### THIS IS IMPLEMENTED SUCH THAT EACH NEW "GET" OPERATION IS AN ENTIRELY NEW BYTEARRAY!!! BE WARNED!!
    '''

    overlay_id: int
    def __init__(self, overlay_id: int) -> None:
        self.overlay_id = overlay_id

    def __get__(self, instance: PMD2Overlays, owner):
        return bytearray(instance.parent_rom.files[self.overlay_id])

    def __set__(self, instance: PMD2Overlays, value: bytearray):
        immutable_overlay = bytes(value)
        instance.parent_rom.files[self.overlay_id] = immutable_overlay



class PMD2Overlays:
    
    
    parent_rom: EoSROMView
    
    def __init__(self, rom: EoSROMView) -> None:
        self.parent_rom = rom
        self.opened_overlays = {}
        
    
    @deprecated("Unused, switched to a different paradigm.")
    def __internal__open_overlay__(self, overlay_id: int) -> bytearray:
        '''
        Makes a mutable bytearray from one of the ROM's overlays. 
        
        Will cache the doled-out bytearray such that any subsequent call to this function will return it instead of making a new, separate copy.
        '''
        if not overlay_id in self.opened_overlays:
            self.opened_overlays[overlay_id] = bytearray(self.parent_rom.files[overlay_id])
    
        return self.opened_overlays[overlay_id]
        

    @deprecated("Unused, switched to a different paradigm")
    def __internal__save_overlay__(self, overlay_id: int):
        
        '''
        Saves the given overlay id back into the ROM. Any further modification to it won't be saved, and it must be re-opened.
        '''
        if self.opened_overlays[overlay_id]:
            self.parent_rom.files[overlay_id] = bytes(self.opened_overlays[overlay_id])
        else:
            print_warning(f"Tried to save an overlay that wasn't currently opened! ID: ( {overlay_id} )")
        
    
    @deprecated("Unused, switched to a different paradigm")    
    def __internal__save_all_currently_opened_overlays__(self): 
        for id, mutable_overlay in self.opened_overlays.items():
            self.parent_rom.files[id] = bytes(mutable_overlay)
        
    
    OVERLAY_00 = MutableOverlayDescriptor(0)
    '''
    From pmdsky-debug:
    > "Contains supporting data and code related to the Top Menu, as well as core networking functions.
    
    > This is loaded together with overlay 1 while in the Top Menu. Since it's in overlay group 2 (together with overlay 10, which is another "data" overlay), this overlay probably plays a similar role. It mentions several files from the BACK folder that are known backgrounds for the Top Menu."
    '''
    OVERLAY_01 = MutableOverlayDescriptor(1)
    '''
    From pmdsky-debug:
    > "Likely controls the top menu.
    
    > This is loaded together with overlay 0 while in the top menu. Since it's in overlay group 1 (together with other "main" overlays like overlay 11 and overlay 29), this is probably the controller.
    
    > Seems to contain code related to Wi-Fi rescue. It mentions several files from the GROUND and BACK folders."
    '''
    OVERLAY_02 = MutableOverlayDescriptor(2)
    '''
    From pmdsky-debug:
    > "Controls the Nintendo WFC Settings interface, accessed from the top menu (Other > Nintendo WFC > Nintendo WFC Settings). Contains code for Nintendo Wi-Fi setup."
    '''
    OVERLAY_03 = MutableOverlayDescriptor(3)
    '''
    From pmdsky-debug:
    > "Controls the Friend Rescue submenu within the top menu."
    '''
    OVERLAY_04 = MutableOverlayDescriptor(4)
    '''
    From pmdsky-debug:
    > "Controls the Trade Items submenu within the top menu."
    '''
    OVERLAY_05 = MutableOverlayDescriptor(5)
    '''
    From pmdsky-debug:
    > "Controls the Trade Team submenu within the top menu."
    '''
    OVERLAY_06 = MutableOverlayDescriptor(6)
    '''
    From pmdsky-debug:
    > "Controls the Wonder Mail S submenu within the top menu."
    '''
    OVERLAY_07 = MutableOverlayDescriptor(7)
    '''
    From pmdsky-debug: 
    > "Controls the Nintendo WFC submenu within the top menu (under \"Other\")."
    '''
    OVERLAY_08 = MutableOverlayDescriptor(8)
    '''
    From pmdsky-debug:
    > "Controls the Send Demo Dungeon submenu within the top menu (under \"Other\")."
    '''
    OVERLAY_09 = MutableOverlayDescriptor(9)
    '''
    From pmdsky-debug:
    > "Controls the Sky Jukebox."
    '''
    OVERLAY_10 = MutableOverlayDescriptor(10)
    '''
    From pmdsky-debug:
    > "Appears to be used both during ground mode and dungeon mode. With dungeon mode, whereas overlay 29 contains the main dungeon engine, this overlay seems to contain routines and data for dungeon mechanics."
    '''
    OVERLAY_11 = MutableOverlayDescriptor(11)
    '''
    From pmdsky-debug:
    > "The script engine.
    
    > This is the "main" overlay of ground mode. The script engine is what runs the ground mode scripts contained in the SCRIPT folder, which are written in a custom scripting language. These scripts encode things like cutscenes, screen transitions, ground mode events, and tons of other things related to ground mode."
    '''
    OVERLAY_12 = MutableOverlayDescriptor(12)
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    OVERLAY_13 = MutableOverlayDescriptor(13)
    '''
    From pmdsky-debug:
    > "Controls the personality test, including the available partners and playable Pokémon. The actual personality test questions are stored in the MESSAGE folder."
    '''
    OVERLAY_14 = MutableOverlayDescriptor(14)
    '''
    From pmdsky-debug:
    > "Runs the sentry duty minigame."
    '''
    OVERLAY_15 = MutableOverlayDescriptor(15)
    '''
    From pmdsky-debug:
    > "Controls the Duskull Bank."
    '''
    OVERLAY_16 = MutableOverlayDescriptor(16)
    '''
    From pmdsky-debug:
    > "Controls Luminous Spring."
    '''
    OVERLAY_17 = MutableOverlayDescriptor(17)
    '''
    From pmdsky-debug:
    > "Controls the Chimecho Assembly."
    '''
    OVERLAY_18 = MutableOverlayDescriptor(18)
    # I spent days reverse-engineering large swaths of this one myself for something in my ROM-hack.
    # my old nemesis.....
    '''
    From pmdsky-debug:
    > "Controls the Electivire Link Shop."
    '''
    OVERLAY_19 = MutableOverlayDescriptor(19)
    '''
    From pmdsky-debug:
    > "Controls Spinda's Juice Bar."
    '''
    OVERLAY_20 = MutableOverlayDescriptor(20)
    '''
    From pmdsky-debug:
    > "Controls the Recycle Shop."
    '''
    OVERLAY_21 = MutableOverlayDescriptor(21)
    '''
    From pmdsky-debug:
    > "Controls the Croagunk Swap Shop."
    '''
    OVERLAY_22 = MutableOverlayDescriptor(22)
    '''
    From pmdsky-debug:
    > "Controls the Kecleon Shop in Treasure Town."
    '''
    OVERLAY_23 = MutableOverlayDescriptor(23)
    '''
    From pmdsky-debug:
    > "Controls Kangaskhan Storage (both in Treasure Town and via Kangaskhan Rocks)."
    '''
    OVERLAY_24 = MutableOverlayDescriptor(24)
    '''
    From pmdsky-debug:
    > "Controls the Chansey Day Care."
    '''
    OVERLAY_25 = MutableOverlayDescriptor(25)
    '''
    From pmdsky-debug:
    > "Controls Xatu Appraisal."
    '''
    OVERLAY_26 = MutableOverlayDescriptor(26)
    '''
    From pmdsky-debug:
    > "Related to mission completion. It's loaded when the dungeon completion summary is shown upon exiting a dungeon and during the cutscenes where you collect mission rewards from clients. May also be related to preparing for dungeon entry."
    '''
    OVERLAY_27 = MutableOverlayDescriptor(27)
    '''
    From pmdsky-debug:
    > "Controls the special episode item discard menu."
    '''
    OVERLAY_28 = MutableOverlayDescriptor(28)
    '''
    From pmdsky-debug:
    > "Controls the staff credits sequence."
    '''
    OVERLAY_29 = MutableOverlayDescriptor(29)
    '''
    From pmdsky-debug:
    > "The dungeon engine.
    
    > This is the "main" overlay of dungeon mode. It controls most things that happen in a Mystery Dungeon, such as dungeon layout generation, dungeon menus, enemy AI, and generally just running each turn while within a dungeon."
    '''
    OVERLAY_30 = MutableOverlayDescriptor(30)
    '''
    From pmdsky-debug:
    > "Controls quicksaving in dungeons."
    '''
    OVERLAY_31 = MutableOverlayDescriptor(31)
    '''
    From pmdsky-debug:
    > "Controls the dungeon menu (during dungeon mode)."
    '''
    OVERLAY_32 = MutableOverlayDescriptor(32)
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    OVERLAY_33 = MutableOverlayDescriptor(33)
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    OVERLAY_34 = MutableOverlayDescriptor(34)
    '''
    From pmdsky-debug:
    > "Related to launching the game.
    
    > There are mention in the strings of logos like the ESRB logo. This only seems to be loaded during the ESRB rating splash screen, so this is likely the sole purpose of this overlay."
    '''
    OVERLAY_35 = MutableOverlayDescriptor(35)
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    