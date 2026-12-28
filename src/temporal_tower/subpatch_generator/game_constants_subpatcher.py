from __future__ import annotations

from temporal_tower.rom.eos_rom import EoSROMView

from .classdef import AbstractTTSubpatcher
from ..rom.game_data.symbol.provider import TTSymbolsProvider

class TTGameConstantsSubpatcher(AbstractTTSubpatcher[TTSymbolsProvider]):
    
    def __internal_get_provider_from_rom__(self, parent: EoSROMView) -> TTSymbolsProvider:
        return parent.symbols_provider