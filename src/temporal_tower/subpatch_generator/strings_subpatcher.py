from __future__ import annotations

from skytemple_files.common.ppmdu_config.data import Pmd2Language, Pmd2StringBlock

from ..rom.eos_rom import EoSROMView
from ..utils.classes import Pair
from ..utils.functions import assert_range

from .classdef import AbstractTTSubpatcher, SubpatchException
from ..rom.game_data.string.provider import TTStringsProvider

from enum import StrEnum




class TTStringsSubpatcher(AbstractTTSubpatcher[TTStringsProvider]):
    
    def __internal_get_provider_from_rom__(self, parent: EoSROMView) -> TTStringsProvider:
        return parent.strings_provider
    
