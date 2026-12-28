from __future__ import annotations

from enum import Enum, StrEnum, ReprEnum
from typing import Self

__all__ = ["LiteralPMD2GameRegion", "LiteralPMD2Languages", "PMD2StringBlocks", "_LiteralPMD2StringBlocksEU", "_LiteralPMD2StringBlocksNA", "_LiteralPMD2StringBlocksJP"]


class LiteralPMD2GameRegion(str, Enum):
    EU = "NA", "EoS_EU"
    '''
    Standard international European release.
    '''
    EU_WVC = "EU", "EoSWVC_EU"
    '''
    European Wii virtual console release.
    '''
    NA = "NA", "EoS_NA"
    '''
    Standard international North-American release.
    '''
    NA_WVC = "NA", "EoSWVC_NA"
    '''
    North-American Wii virusal console release.
    '''
    JP = "JP", "EoS_JP"
    '''
    Initial Japanese release.
    '''
    
    _game_id_: str
    
    def __new__(cls, value, game_id) -> Self:
        obj = str.__new__(cls, value)
        obj._value_ = value
        obj._game_id_ = game_id
       
        return obj
    
    
    @property
    def game_id(self):
        return self._game_id_
    
    
    
    
    

class LiteralPMD2Languages(str, Enum):
    ENGLISH = "en-US", [LiteralPMD2GameRegion.NA, LiteralPMD2GameRegion.EU]
    '''
    Valid in: **NA**, **EU**
    '''
    JAPANESE = "jp-JP", [LiteralPMD2GameRegion.JP]
    '''
    Valid only in: **JP**
    '''
    FRENCH = "fr-FR", [LiteralPMD2GameRegion.EU]
    '''
    Valid only in: **EU**
    '''
    GERMAN = "de-DE", [LiteralPMD2GameRegion.EU]
    '''
    Valid only in: **EU**
    '''
    ITALIAN = "it-IT", [LiteralPMD2GameRegion.EU]
    '''
    Valid only in: **EU**
    '''
    SPANISH = "es-ES", [LiteralPMD2GameRegion.EU]
    '''
    Valid only in: **EU**
    '''
    
    
    _valid_regions_: list[LiteralPMD2GameRegion]
    
    def __new__(cls, value, valid_regions) -> Self:
        obj = str.__new__(cls, value)
        obj._value_ = value
        obj._valid_regions_ = valid_regions
        return obj
    
        
    
    @property
    def valid_regions(self):
        return self._valid_regions_
    
    
    



class _LiteralPMD2StringBlocksNA(StrEnum):
    '''
    Community-defined groupings of text string IDs. North-American release.
    '''
    FRIEND_RESCUE_SET_PHRASES = "Friend Rescue Set Phrases"
    FRIEND_RESCUE_MESSAGE_INPUT_STRINGS = "Friend Rescue Message Input Strings"
    DEBUG_STRINGS_GAME_INIT = "Debug Strings (Game Init)"
    UTIL_STRINGS = "Util Strings"
    CHAPTER_AND_SPECIAL_EPISODE_STRINGS = "Chapter and Special Episode Strings"
    EXPLORER_RANKS_NAMES = "Explorer Ranks Names"
    DEFAULT_MENU_STRINGS_1 = "Default Menu Strings 1"
    DEFAULT_MENU_STRINGS_2 = "Default Menu Strings 2"
    DEBUG_STRINGS_MAIN_MENU = "Debug Strings (Main Menu)"
    DEFAULT_TEAM_NAMES = "Default Team Names"
    SAVE_DATA_STRINGS = "Save Data Strings"
    PRIZE_TICKET_STRINGS = "Prize Ticket Strings"
    JOB_DEBRIEFING_RELATED_STRINGS_PRIMARY = "Job Debriefing Related Strings (Primary)"
    JOB_DEBRIEFING_RELATED_STRINGS_SECONDARY = "Job Debriefing Related Strings (Secondary)"
    DUNGEON_ITEM_ACTION_MENU_STRINGS = "Dungeon Item Action Menu Strings"
    GUMMI_FEEDBACK = "Gummi Feedback"
    DUNGEON_ITEM_PICKUP_MENU_STRINGS = "Dungeon Item Pickup Menu Strings"
    STORAGE_SPACE_FULL_STRINGS = "Storage Space Full Strings"
    TREASURE_BAG_FULL_STRINGS = "Treasure Bag Full Strings"
    NEW_RECRUIT_FULL_STRINGS = "New Recruit Full Strings"
    KANGASKHAN_STORAGE_FILTER_STRINGS = "Kangaskhan Storage Filter Strings"
    KANGASKHAN_STORAGE_STRINGS = "Kangaskhan Storage Strings"
    KECLEON_MARKET_STRINGS = "Kecleon Market Strings"
    DUSKULL_BANK_STRINGS = "Duskull Bank Strings"
    CHANSEY_DAY_CARE_STRINGS = "Chansey Day Care Strings"
    CROAGUNK_SWAP_SHOP_STRINGS = "Croagunk Swap Shop Strings"
    XATU_APPRAISAL_STRINGS = "Xatu Appraisal Strings"
    ELECTIVIRE_LINK_SHOP_STRINGS = "Electivire Link Shop Strings"
    CHIMECHO_ASSEMBLY_STRINGS = "Chimecho Assembly Strings"
    LUMINOUS_SPRING_STRINGS = "Luminous Spring Strings"
    DIARY_STRINGS = "Diary Strings"
    LEVEL_UP_STRINGS = "Level Up Strings"
    EXCLUSIVE_ITEMS_STRINGS = "Exclusive Items Strings"
    SPECIAL_EPISODE_ITEM_HANDLING_STRINGS = "Special Episode Item Handling Strings"
    DEMO_DUNGEON_STRINGS = "Demo Dungeon Strings"
    SKY_JUKEBOX_MENU_STRINGS = "Sky Jukebox Menu Strings"
    MUSIC_TRACKS = "Music Tracks"
    PERSONALITY_QUIZ_QUESTIONS = "Personality Quiz Questions"
    PERSONALITY_QUIZ_ANSWERS = "Personality Quiz Answers"
    PERSONALITY_QUIZ_RESULTS = "Personality Quiz Results"
    PERSONALITY_QUIZ_AURA = "Personality Quiz Aura"
    PARTNER_SELECTION_STRINGS = "Partner Selection Strings"
    NEW_GAME_WELCOME = "New Game Welcome"
    PERSONALITY_QUIZ_AURA_FINGER_MOVE = "Personality Quiz Aura Finger Move"
    PERSONALITY_QUIZ_DEBUG_BREAKDOWN = "Personality Quiz Debug (Breakdown)"
    PERSONALITY_QUIZ_DEBUG_COLORED = "Personality Quiz Debug (Colored)"
    SENTRY_DUTY_STRINGS = "Sentry Duty Strings"
    SENTRY_DUTY_HINTS = "Sentry Duty Hints"
    DUNGEON_ITEM_USAGE_BASIC = "Dungeon Item Usage (Basic)"
    DUNGEON_MENU_STRINGS_PRIMARY = "Dungeon Menu Strings (Primary)"
    DUNGEON_STATUS_EFFECT_STRINGS = "Dungeon Status Effect Strings"
    DUNGEON_MENU_STRINGS_DETAILS = "Dungeon Menu Strings (Details)"
    DUNGEON_MENU_STRINGS_SECONDARY = "Dungeon Menu Strings (Secondary)"
    DUNGEON_DEFEATED_DIALOGUE_STRINGS = "Dungeon Defeated Dialogue Strings"
    DUNGEON_CLEARED_DIALOGUE_STRINGS = "Dungeon Cleared Dialogue Strings"
    DUNGEON_ITEM_USAGE_BAG = "Dungeon Item Usage (Bag)"
    WEATHER_CHANGE_FEEDBACK = "Weather Change Feedback"
    WEATHER_NAMES = "Weather Names"
    FLOORWIDE_STATUS = "Floor-Wide Status"
    STORY_MISSION_OBJECTIVES = "Story Mission Objectives"
    MISSION_FAILURE_FAINT_STRINGS = "Mission Failure/Faint Strings"
    SPEED_CHANGE_FEEDBACK = "Speed Change Feedback"
    DUNGEON_POTENTIAL_RECRUIT_STRINGS = "Dungeon Potential Recruit Strings"
    DUNGEON_GUMMI_FEEDBACK = "Dungeon Gummi Feedback"
    TRAPS_FEEDBACK_PRIMARY = "Traps Feedback (Primary)"
    NOTHING_AT_FEET_STRING = "Nothing At Feet String"
    DUNGEON_FRIEND_RESCUE_STRINGS = "Dungeon Friend Rescue Strings"
    DUNGEON_GENERAL_FEEDBACK_1 = "Dungeon General Feedback 1"
    DUNGEON_GENERAL_FEEDBACK_2 = "Dungeon General Feedback 2"
    SOMETHINGS_STIRRING_STRINGS = "Something's Stirring Strings"
    DUNGEON_GENERAL_FEEDBACK_3 = "Dungeon General Feedback 3"
    DUNGEON_NEW_RECRUIT_STRINGS = "Dungeon New Recruit Strings"
    DUNGEON_GENERAL_FEEDBACK_4 = "Dungeon General Feedback 4"
    STATUS_EFFECT_RESOLVED_FEEDBACK = "Status Effect Resolved Feedback"
    STATUS_EFFECT_APPLY_FEEDBACK = "Status Effect Apply Feedback"
    POKEMON_STATS_CHANGE_FEEDBACK_1 = "Pokemon Stats Change Feedback 1"
    STATUS_EFFECT_PROTECT_FEEDBACK_1 = "Status Effect Protect Feedback 1"
    PP_RECOVER_STRINGS = "PP Recover Strings"
    CONVERSION_SKETCH_STRINGS = "Conversion/Sketch Strings"
    STATUS_EFFECT_PROTECT_FEEDBACK_2 = "Status Effect Protect Feedback 2"
    DUNGEON_POKEMON_STAT_NAMES = "Dungeon Pokemon Stat Names"
    POKEMON_STATS_CHANGE_FEEDBACK_2 = "Pokemon Stats Change Feedback 2"
    DUNGEON_GENERAL_FEEDBACK_5 = "Dungeon General Feedback 5"
    MISSION_FEEDBACK = "Mission Feedback"
    DUNGEON_GENERAL_FEEDBACK_6 = "Dungeon General Feedback 6"
    KECLEON_DUNGEON_SHOP_STRINGS = "Kecleon Dungeon Shop Strings"
    ANCHORED_FEEDBACK = "Anchored Feedback"
    TRAPS_FEEDBACK_SECONDARY = "Traps Feedback (Secondary)"
    DUNGEON_GENERAL_FEEDBACK_7 = "Dungeon General Feedback 7"
    MOVE_FEEDBACK_PRIMARY = "Move Feedback (Primary)"
    DUNGEON_LEVEL_UP_DETAIL_STRINGS = "Dungeon Level Up Detail Strings"
    KIRLIA_SECRET_BAZAAR_STRINGS = "Kirlia Secret Bazaar Strings"
    GRAB_BAGS_SHOP_STRINGS = "Grab Bags Shop Strings"
    SHEDINJA_SHOP_STRINGS = "Shedinja Shop Strings"
    MIME_JR_SPA_STRINGS = "Mime Jr. Spa Strings"
    SWALOTS_SHOP_STRINGS = "Swalot's Shop Strings"
    TEAM_TACTICS_MENU_STRINGS = "Team Tactics Menu Strings"
    ITEM_BECAME_STICKY_STRING = "Item Became Sticky String"
    POKEMON_LEVEL_UP_DIALOGUE = "Pokemon LEVEL_UP Dialogue"
    POKEMON_WAIT_DIALOGUE = "Pokemon WAIT Dialogue"
    POKEMON_HEALTHY_DIALOGUE = "Pokemon HEALTHY Dialogue"
    POKEMON_HALF_LIFE_DIALOGUE = "Pokemon HALF_LIFE Dialogue"
    POKEMON_PINCH_DIALOGUE = "Pokemon PINCH Dialogue"
    POKEMON_GROUND_WAIT_DIALOGUE = "Pokemon GROUND_WAIT Dialogue"
    ITEM_NAMES = "Item Names"
    MOVE_NAMES = "Move Names"
    POKEMON_NAMES = "Pokemon Names"
    POKEMON_CATEGORIES = "Pokemon Categories"
    TACTICS_NAMES = "Tactics Names"
    TACTICS_DESCRIPTIONS = "Tactics Descriptions"
    IQ_SKILLS_NAMES = "IQ Skills Names"
    IQ_SKILLS_DESCRIPTIONS = "IQ Skills Descriptions"
    MOVE_TARGETS_STRINGS = "Move Targets Strings"
    ACCURACY_POWER_STARS_RATINGS = "Accuracy/Power Stars Ratings"
    ALWAYS_HIT_NO_DAMAGE_STRINGS = "Always Hit/No Damage Strings"
    MOVE_DESCRIPTIONS = "Move Descriptions"
    ITEM_LONG_DESCRIPTIONS = "Item Long Descriptions"
    ITEM_SHORT_DESCRIPTIONS = "Item Short Descriptions"
    TRAP_NAMES = "Trap Names"
    TRAP_DESCRIPTIONS = "Trap Descriptions"
    STATUS_NAMES_AND_DESCRIPTIONS = "Status Names and Descriptions"
    AUXILIARY_MOVE_DESCRIPTIONS = "Auxiliary Move Descriptions"
    TYPE_NAMES = "Type Names"
    ABILITY_NAMES = "Ability Names"
    ABILITY_DESCRIPTIONS = "Ability Descriptions"
    WIRELESS_CONNECTION_STRINGS = "Wireless Connection Strings"
    FRIEND_CODE_STRINGS = "Friend Code Strings"
    EMAIL_STRINGS = "Email Strings"
    WIFI_CONNECTION_STRINGS = "Wi-fi Connection Strings"
    WONDER_MAIL_S_STRINGS = "Wonder Mail S Strings"
    GAME_TRADE_STRINGS = "Game Trade Strings"
    MISSION_BOARD_STRINGS = "Mission Board Strings"
    SOS_MAIL_STRINGS = "SOS Mail Strings"
    MISSION_TITLE_SET_PHRASES = "Mission Title Set Phrases"
    MISSION_DESCRIPTION_SET_PHRASES = "Mission Description Set Phrases"
    MISSION_DETAIL_STRINGS = "Mission Detail Strings"
    MISSION_OBJECTIVE_STRINGS = "Mission Objective Strings"
    DEBUG_STRINGS_MISSION = "Debug Strings (Mission)"
    DEBUG_STRINGS_SWITCH = "Debug Strings (Switch)"
    DEBUG_STRINGS_DATA = "Debug Strings (Data)"
    DEBUG_STRINGS_CHECKS = "Debug Strings (Checks)"
    DEBUG_STRINGS_GENERAL = "Debug Strings (General)"
    DEBUG_STRINGS_MANIPULATION = "Debug Strings (Manipulation)"
    DEBUG_STRINGS_TESTING = "Debug Strings (Testing)"
    DEBUG_STRINGS_SCRIPTS = "Debug Strings (Scripts)"
    DEBUG_STRINGS_MENU = "Debug Strings (Menu)"
    DEBUG_STRINGS_STATUS = "Debug Strings (Status)"
    DEBUG_STRINGS_DUNGEON_1 = "Debug Strings (Dungeon 1)"
    PORTRAIT_NAMES = "Portrait Names"
    DEBUG_STRINGS_DUNGEON_2 = "Debug Strings (Dungeon 2)"
    DEBUG_STRINGS_PKMN_STORAGE = "Debug Strings (PKMN Storage)"
    DEBUG_STRINGS_MESSAGE = "Debug Strings (Message)"
    DEBUG_STRINGS_TRIGGERS = "Debug Strings (Triggers)"
    DEBUG_STRINGS_BULLETIN_1 = "Debug Strings (Bulletin 1)"
    DEBUG_STRINGS_BULLETIN_2 = "Debug Strings (Bulletin 2)"
    DEBUG_STRINGS_MAIL = "Debug Strings (Mail)"
    DEBUG_STRINGS_NAME = "Debug Strings (Name)"
    DEBUG_STRINGS_PARAMETERS = "Debug Strings (Parameters)"
    DEBUG_STRINGS_COUNTER = "Debug Strings (Counter)"
    GAME_AND_DUNGEON_HINTS = "Game and Dungeon Hints"
    ADVENTURE_LOG_ENTRIES = "Adventure Log Entries"
    GROUND_MAP_NAMES = "Ground Map Names"
    DUNGEON_NAMES_MAIN = "Dungeon Names (Main)"
    DUNGEON_NAMES_SELECTION = "Dungeon Names (Selection)"
    DUNGEON_NAMES_SETDUNGEONBANNER = "Dungeon Names (SetDungeonBanner)"
    DUNGEON_NAMES_BANNER = "Dungeon Names (Banner)"
    STAFF_ROLL_1 = "Staff Roll 1"
    SPECIAL_MISSION_STRINGS = "Special Mission Strings"
    SUPER_HASBRELLO_AND_BIDOOF_FAMILY = "Super Hasbrello and Bidoof Family"
    SPINDAS_JUICE_BAR_STRINGS = "Spinda's Juice Bar Strings"
    RECYCLE_SHOP_STRINGS = "Recycle Shop Strings"
    STAFF_ROLL_2 = "Staff Roll 2"
    STAFF_ROLL_3 = "Staff Roll 3"
    NEW_POKEMON_NAMES = "New Pokemon Names"
    NEW_POKEMON_CATEGORIES = "New Pokemon Categories"


class _LiteralPMD2StringBlocksEU(StrEnum):
    '''
    Community-defined groupings of text string IDs. European release.
    '''
    FRIEND_RESCUE_SET_PHRASES = "Friend Rescue Set Phrases"
    FRIEND_RESCUE_MESSAGE_INPUT_STRINGS = "Friend Rescue Message Input Strings"
    DEBUG_STRINGS_GAME_INIT = "Debug Strings (Game Init)"
    UTIL_STRINGS = "Util Strings"
    CHAPTER_AND_SPECIAL_EPISODE_STRINGS = "Chapter and Special Episode Strings"
    EXPLORER_RANKS_NAMES = "Explorer Ranks Names"
    DEFAULT_MENU_STRINGS_1 = "Default Menu Strings 1"
    DEFAULT_MENU_STRINGS_2 = "Default Menu Strings 2"
    DEBUG_STRINGS_MAIN_MENU = "Debug Strings (Main Menu)"
    DEFAULT_TEAM_NAMES = "Default Team Names"
    SAVE_DATA_STRINGS = "Save Data Strings"
    PRIZE_TICKET_STRINGS = "Prize Ticket Strings"
    JOB_DEBRIEFING_RELATED_STRINGS_PRIMARY = "Job Debriefing Related Strings (Primary)"
    JOB_DEBRIEFING_RELATED_STRINGS_SECONDARY = "Job Debriefing Related Strings (Secondary)"
    DUNGEON_ITEM_ACTION_MENU_STRINGS = "Dungeon Item Action Menu Strings"
    GUMMI_FEEDBACK = "Gummi Feedback"
    DUNGEON_ITEM_PICKUP_MENU_STRINGS = "Dungeon Item Pickup Menu Strings"
    STORAGE_SPACE_FULL_STRINGS = "Storage Space Full Strings"
    TREASURE_BAG_FULL_STRINGS = "Treasure Bag Full Strings"
    NEW_RECRUIT_FULL_STRINGS = "New Recruit Full Strings"
    KANGASKHAN_STORAGE_FILTER_STRINGS = "Kangaskhan Storage Filter Strings"
    KANGASKHAN_STORAGE_STRINGS = "Kangaskhan Storage Strings"
    KECLEON_MARKET_STRINGS = "Kecleon Market Strings"
    DUSKULL_BANK_STRINGS = "Duskull Bank Strings"
    CHANSEY_DAY_CARE_STRINGS = "Chansey Day Care Strings"
    CROAGUNK_SWAP_SHOP_STRINGS = "Croagunk Swap Shop Strings"
    XATU_APPRAISAL_STRINGS = "Xatu Appraisal Strings"
    ELECTIVIRE_LINK_SHOP_STRINGS = "Electivire Link Shop Strings"
    CHIMECHO_ASSEMBLY_STRINGS = "Chimecho Assembly Strings"
    LUMINOUS_SPRING_STRINGS = "Luminous Spring Strings"
    DIARY_STRINGS = "Diary Strings"
    LEVEL_UP_STRINGS = "Level Up Strings"
    EXCLUSIVE_ITEMS_STRINGS = "Exclusive Items Strings"
    SPECIAL_EPISODE_ITEM_HANDLING_STRINGS = "Special Episode Item Handling Strings"
    DEMO_DUNGEON_STRINGS = "Demo Dungeon Strings"
    SKY_JUKEBOX_MENU_STRINGS = "Sky Jukebox Menu Strings"
    MUSIC_TRACKS = "Music Tracks"
    PERSONALITY_QUIZ_QUESTIONS = "Personality Quiz Questions"
    PERSONALITY_QUIZ_ANSWERS = "Personality Quiz Answers"
    PERSONALITY_QUIZ_RESULTS = "Personality Quiz Results"
    PERSONALITY_QUIZ_AURA = "Personality Quiz Aura"
    PARTNER_SELECTION_STRINGS = "Partner Selection Strings"
    NEW_GAME_WELCOME = "New Game Welcome"
    PERSONALITY_QUIZ_AURA_FINGER_MOVE = "Personality Quiz Aura Finger Move"
    PERSONALITY_QUIZ_DEBUG_BREAKDOWN = "Personality Quiz Debug (Breakdown)"
    PERSONALITY_QUIZ_DEBUG_COLORED = "Personality Quiz Debug (Colored)"
    SENTRY_DUTY_STRINGS = "Sentry Duty Strings"
    SENTRY_DUTY_HINTS = "Sentry Duty Hints"
    DUNGEON_ITEM_USAGE_BASIC = "Dungeon Item Usage (Basic)"
    DUNGEON_MENU_STRINGS_PRIMARY = "Dungeon Menu Strings (Primary)"
    DUNGEON_STATUS_EFFECT_STRINGS = "Dungeon Status Effect Strings"
    DUNGEON_MENU_STRINGS_DETAILS = "Dungeon Menu Strings (Details)"
    DUNGEON_MENU_STRINGS_SECONDARY = "Dungeon Menu Strings (Secondary)"
    DUNGEON_DEFEATED_DIALOG_STRINGS = "Dungeon Defeated Dialog Strings"
    DUNGEON_CLEARED_DIALOG_STRINGS = "Dungeon Cleared Dialog Strings"
    DUNGEON_ITEM_USAGE_BAG = "Dungeon Item Usage (Bag)"
    WEATHER_CHANGE_FEEDBACK = "Weather Change Feedback"
    WEATHER_NAMES = "Weather Names"
    FLOORWIDE_STATUS = "Floor-Wide Status"
    STORY_MISSION_OBJECTIVES = "Story Mission Objectives"
    MISSION_FAILURE_FAINT_STRINGS = "Mission Failure/Faint Strings"
    SPEED_CHANGE_FEEDBACK = "Speed Change Feedback"
    DUNGEON_POTENTIAL_RECRUIT_STRINGS = "Dungeon Potential Recruit Strings"
    DUNGEON_GUMMI_FEEDBACK = "Dungeon Gummi Feedback"
    TRAPS_FEEDBACK_PRIMARY = "Traps Feedback (Primary)"
    NOTHING_AT_FEET_STRING = "Nothing At Feet String"
    DUNGEON_FRIEND_RESCUE_STRINGS = "Dungeon Friend Rescue Strings"
    DUNGEON_GENERAL_FEEDBACK_1 = "Dungeon General Feedback 1"
    DUNGEON_GENERAL_FEEDBACK_2 = "Dungeon General Feedback 2"
    SOMETHINGS_STIRRING_STRINGS = "Something's Stirring Strings"
    DUNGEON_GENERAL_FEEDBACK_3 = "Dungeon General Feedback 3"
    DUNGEON_NEW_RECRUIT_STRINGS = "Dungeon New Recruit Strings"
    DUNGEON_GENERAL_FEEDBACK_4 = "Dungeon General Feedback 4"
    STATUS_EFFECT_RESOLVED_FEEDBACK = "Status Effect Resolved Feedback"
    STATUS_EFFECT_APPLY_FEEDBACK = "Status Effect Apply Feedback"
    POKEMON_STATS_CHANGE_FEEDBACK_1 = "Pokemon Stats Change Feedback 1"
    STATUS_EFFECT_PROTECT_FEEDBACK_1 = "Status Effect Protect Feedback 1"
    PP_RECOVER_STRINGS = "PP Recover Strings"
    CONVERSION_SKETCH_STRINGS = "Conversion/Sketch Strings"
    STATUS_EFFECT_PROTECT_FEEDBACK_2 = "Status Effect Protect Feedback 2"
    DUNGEON_POKEMON_STAT_NAMES = "Dungeon Pokemon Stat Names"
    POKEMON_STATS_CHANGE_FEEDBACK_2 = "Pokemon Stats Change Feedback 2"
    DUNGEON_GENERAL_FEEDBACK_5 = "Dungeon General Feedback 5"
    MISSION_FEEDBACK = "Mission Feedback"
    DUNGEON_GENERAL_FEEDBACK_6 = "Dungeon General Feedback 6"
    KECLEON_DUNGEON_SHOP_STRINGS = "Kecleon Dungeon Shop Strings"
    ANCHORED_FEEDBACK = "Anchored Feedback"
    TRAPS_FEEDBACK_SECONDARY = "Traps Feedback (Secondary)"
    DUNGEON_GENERAL_FEEDBACK_7 = "Dungeon General Feedback 7"
    MOVE_FEEDBACK_PRIMARY = "Move Feedback (Primary)"
    DUNGEON_LEVEL_UP_DETAIL_STRINGS = "Dungeon Level Up Detail Strings"
    KIRLIA_SECRET_BAZAAR_STRINGS = "Kirlia Secret Bazaar Strings"
    GRAB_BAGS_SHOP_STRINGS = "Grab Bags Shop Strings"
    SHEDINJA_SHOP_STRINGS = "Shedinja Shop Strings"
    MIME_JR_SPA_STRINGS = "Mime Jr. Spa Strings"
    SWALOTS_SHOP_STRINGS = "Swalot's Shop Strings"
    TEAM_TACTICS_MENU_STRINGS = "Team Tactics Menu Strings"
    ITEM_BECAME_STICKY_STRING = "Item Became Sticky String"
    POKEMON_LEVEL_UP_DIALOGUE = "Pokemon LEVEL_UP Dialogue"
    POKEMON_WAIT_DIALOGUE = "Pokemon WAIT Dialogue"
    POKEMON_HEALTHY_DIALOGUE = "Pokemon HEALTHY Dialogue"
    POKEMON_HALF_LIFE_DIALOGUE = "Pokemon HALF_LIFE Dialogue"
    POKEMON_PINCH_DIALOGUE = "Pokemon PINCH Dialogue"
    POKEMON_GROUND_WAIT_DIALOGUE = "Pokemon GROUND_WAIT Dialogue"
    ITEM_NAMES = "Item Names"
    MOVE_NAMES = "Move Names"
    POKEMON_NAMES = "Pokemon Names"
    POKEMON_CATEGORIES = "Pokemon Categories"
    TACTICS_NAMES = "Tactics Names"
    TACTICS_DESCRIPTIONS = "Tactics Descriptions"
    IQ_SKILLS_NAMES = "IQ Skills Names"
    IQ_SKILLS_DESCRIPTIONS = "IQ Skills Descriptions"
    MOVE_TARGETS_STRINGS = "Move Targets Strings"
    ACCURACY_POWER_STARS_RATINGS = "Accuracy/Power Stars Ratings"
    ALWAYS_HIT_NO_DAMAGE_STRINGS = "Always Hit/No Damage Strings"
    MOVE_DESCRIPTIONS = "Move Descriptions"
    ITEM_LONG_DESCRIPTIONS = "Item Long Descriptions"
    ITEM_SHORT_DESCRIPTIONS = "Item Short Descriptions"
    TRAP_NAMES = "Trap Names"
    TRAP_DESCRIPTIONS = "Trap Descriptions"
    STATUS_NAMES_AND_DESCRIPTIONS = "Status Names and Descriptions"
    AUXILIARY_MOVE_DESCRIPTIONS = "Auxiliary Move Descriptions"
    TYPE_NAMES = "Type Names"
    ABILITY_NAMES = "Ability Names"
    ABILITY_DESCRIPTIONS = "Ability Descriptions"
    WIRELESS_CONNECTION_STRINGS = "Wireless Connection Strings"
    FRIEND_CODE_STRINGS = "Friend Code Strings"
    EMAIL_STRINGS = "Email Strings"
    WIFI_CONNECTION_STRINGS = "Wi-fi Connection Strings"
    WONDER_MAIL_S_STRINGS = "Wonder Mail S Strings"
    GAME_TRADE_STRINGS = "Game Trade Strings"
    MISSION_BOARD_STRINGS = "Mission Board Strings"
    SOS_MAIL_STRINGS = "SOS Mail Strings"
    MISSION_TITLE_SET_PHRASES = "Mission Title Set Phrases"
    MISSION_DESCRIPTION_SET_PHRASES = "Mission Description Set Phrases"
    MISSION_DETAIL_STRINGS = "Mission Detail Strings"
    MISSION_OBJECTIVE_STRINGS = "Mission Objective Strings"
    DEBUG_STRINGS_MISSION = "Debug Strings (Mission)"
    DEBUG_STRINGS_SWITCH = "Debug Strings (Switch)"
    DEBUG_STRINGS_DATA = "Debug Strings (Data)"
    DEBUG_STRINGS_CHECKS = "Debug Strings (Checks)"
    DEBUG_STRINGS_GENERAL = "Debug Strings (General)"
    DEBUG_STRINGS_MANIPULATION = "Debug Strings (Manipulation)"
    DEBUG_STRINGS_TESTING = "Debug Strings (Testing)"
    DEBUG_STRINGS_SCRIPTS = "Debug Strings (Scripts)"
    DEBUG_STRINGS_MENU = "Debug Strings (Menu)"
    DEBUG_STRINGS_STATUS = "Debug Strings (Status)"
    DEBUG_STRINGS_DUNGEON_1 = "Debug Strings (Dungeon 1)"
    PORTRAIT_NAMES = "Portrait Names"
    DEBUG_STRINGS_DUNGEON_2 = "Debug Strings (Dungeon 2)"
    DEBUG_STRINGS_PKMN_STORAGE = "Debug Strings (PKMN Storage)"
    DEBUG_STRINGS_MESSAGE = "Debug Strings (Message)"
    DEBUG_STRINGS_TRIGGERS = "Debug Strings (Triggers)"
    DEBUG_STRINGS_BULLETIN_1 = "Debug Strings (Bulletin 1)"
    DEBUG_STRINGS_BULLETIN_2 = "Debug Strings (Bulletin 2)"
    DEBUG_STRINGS_MAIL = "Debug Strings (Mail)"
    DEBUG_STRINGS_NAME = "Debug Strings (Name)"
    DEBUG_STRINGS_PARAMETERS = "Debug Strings (Parameters)"
    DEBUG_STRINGS_COUNTER = "Debug Strings (Counter)"
    GAME_AND_DUNGEON_HINTS = "Game and Dungeon Hints"
    ADVENTURE_LOG_ENTRIES = "Adventure Log Entries"
    GROUND_MAP_NAMES = "Ground Map Names"
    DUNGEON_NAMES_MAIN = "Dungeon Names (Main)"
    DUNGEON_NAMES_SELECTION = "Dungeon Names (Selection)"
    DUNGEON_NAMES_SETDUNGEONBANNER = "Dungeon Names (SetDungeonBanner)"
    DUNGEON_NAMES_BANNER = "Dungeon Names (Banner)"
    STAFF_ROLL_1 = "Staff Roll 1"
    SPECIAL_MISSION_STRINGS = "Special Mission Strings"
    SUPER_HASBRELLO_AND_BIDOOF_FAMILY = "Super Hasbrello and Bidoof Family"
    SPINDAS_JUICE_BAR_STRINGS = "Spinda's Juice Bar Strings"
    RECYCLE_SHOP_STRINGS = "Recycle Shop Strings"
    STAFF_ROLL_2 = "Staff Roll 2"
    STAFF_ROLL_3 = "Staff Roll 3"
    NEW_POKEMON_NAMES = "New Pokemon Names"
    NEW_POKEMON_CATEGORIES = "New Pokemon Categories"


class _LiteralPMD2StringBlocksJP(StrEnum):
    '''
    Community-defined groupings of text string IDs. Japanese release.
    '''
    DEBUG_STRINGS_GAME_INIT = "Debug Strings (Game Init)"
    UTIL_STRINGS = "Util Strings"
    CHAPTER_AND_SPECIAL_EPISODE_STRINGS = "Chapter and Special Episode Strings"
    GROUND_MAP_NAMES = "Ground Map Names"
    DUNGEON_NAMES_MAIN = "Dungeon Names (Main)"
    DUNGEON_NAMES_SELECTION = "Dungeon Names (Selection)"
    STORY_MISSION_OBJECTIVES = "Story Mission Objectives"
    EXPLORER_RANKS_NAMES = "Explorer Ranks Names"
    DEFAULT_MENU_STRINGS_1 = "Default Menu Strings 1"
    DEBUG_STRINGS_SWITCH = "Debug Strings (Switch)"
    DEFAULT_MENU_STRINGS_2 = "Default Menu Strings 2"
    DEBUG_STRINGS_MAIN_MENU = "Debug Strings (Main Menu)"
    DEBUG_STRINGS_GENERAL = "Debug Strings (General)"
    DEFAULT_TEAM_NAMES = "Default Team Names"
    SAVE_DATA_STRINGS = "Save Data Strings"
    DEBUG_STRINGS_DATA = "Debug Strings (Data)"
    ENTER_DUNGEON_STRINGS = "Enter Dungeon Strings"
    PRIZE_TICKET_STRINGS = "Prize Ticket Strings"
    SUPER_HASBRELLO_AND_BIDOOF_FAMILY = "Super Hasbrello and Bidoof Family"
    JOB_DEBRIEFING_RELATED_STRINGS_PRIMARY = "Job Debriefing Related Strings (Primary)"
    DEBUG_STRINGS_MANIPULATION = "Debug Strings (Manipulation)"
    SPECIAL_EPISODE_ITEM_HANDLING_STRINGS = "Special Episode Item Handling Strings"
    SKY_JUKEBOX_MENU_STRINGS = "Sky Jukebox Menu Strings"
    MUSIC_TRACKS = "Music Tracks"
    DEBUG_STRINGS_TESTING = "Debug Strings (Testing)"
    DEBUG_STRINGS_SCRIPTS = "Debug Strings (Scripts)"
    DEBUG_STRINGS_COUNTER = "Debug Strings (Counter)"
    MISSION_FAILURE_FAINT_STRINGS = "Mission Failure/Faint Strings"
    SPEED_CHANGE_FEEDBACK = "Speed Change Feedback"
    DUNGEON_POTENTIAL_RECRUIT_STRINGS = "Dungeon Potential Recruit Strings"
    DUNGEON_GUMMI_FEEDBACK = "Dungeon Gummi Feedback"
    TRAPS_FEEDBACK_PRIMARY = "Traps Feedback (Primary)"
    DUNGEON_NAMES_BANNER = "Dungeon Names (Banner)"
    DUNGEON_NAMES_SETDUNGEONBANNER = "Dungeon Names (SetDungeonBanner)"
    NOTHING_AT_FEET_STRING = "Nothing At Feet String"
    DUNGEON_ITEM_USAGE_BAG = "Dungeon Item Usage (Bag)"
    DUNGEON_FRIEND_RESCUE_STRINGS = "Dungeon Friend Rescue Strings"
    DUNGEON_GENERAL_FEEDBACK_1 = "Dungeon General Feedback 1"
    KIRLIA_SECRET_BAZAAR_STRINGS = "Kirlia Secret Bazaar Strings"
    GRAB_BAGS_SHOP_STRINGS = "Grab Bags Shop Strings"
    SHEDINJA_SHOP_STRINGS = "Shedinja Shop Strings"
    MIME_JR_SPA_STRINGS = "Mime Jr. Spa Strings"
    SWALOTS_SHOP_STRINGS = "Swalot's Shop Strings"
    DUNGEON_GENERAL_FEEDBACK_2 = "Dungeon General Feedback 2"
    SOMETHINGS_STIRRING_STRINGS = "Something's Stirring Strings"
    DUNGEON_GENERAL_FEEDBACK_3 = "Dungeon General Feedback 3"
    ITEM_BECAME_STICKY_STRING = "Item Became Sticky String"
    DUNGEON_NEW_RECRUIT_STRINGS = "Dungeon New Recruit Strings"
    DUNGEON_GENERAL_FEEDBACK_4 = "Dungeon General Feedback 4"
    STATUS_EFFECT_RESOLVED_FEEDBACK = "Status Effect Resolved Feedback"
    STATUS_EFFECT_APPLY_FEEDBACK = "Status Effect Apply Feedback"
    POKEMON_STATS_CHANGE_FEEDBACK_1 = "Pokemon Stats Change Feedback 1"
    STATUS_EFFECT_PROTECT_FEEDBACK_1 = "Status Effect Protect Feedback 1"
    PP_RECOVER_STRINGS = "PP Recover Strings"
    CONVERSION_SKETCH_STRINGS = "Conversion/Sketch Strings"
    STATUS_EFFECT_PROTECT_FEEDBACK_2 = "Status Effect Protect Feedback 2"
    DUNGEON_POKEMON_STAT_NAMES = "Dungeon Pokemon Stat Names"
    POKEMON_STATS_CHANGE_FEEDBACK_2 = "Pokemon Stats Change Feedback 2"
    DUNGEON_GENERAL_FEEDBACK_5 = "Dungeon General Feedback 5"
    MISSION_FEEDBACK = "Mission Feedback"
    DUNGEON_GENERAL_FEEDBACK_6 = "Dungeon General Feedback 6"
    KECLEON_DUNGEON_SHOP_STRINGS = "Kecleon Dungeon Shop Strings"
    ANCHORED_FEEDBACK = "Anchored Feedback"
    TRAPS_FEEDBACK_SECONDARY = "Traps Feedback (Secondary)"
    DUNGEON_GENERAL_FEEDBACK_7 = "Dungeon General Feedback 7"
    WEATHER_CHANGE_FEEDBACK = "Weather Change Feedback"
    DEBUG_STRINGS_MENU = "Debug Strings (Menu)"
    DEBUG_STRINGS_STATUS = "Debug Strings (Status)"
    ITEM_NAMES = "Item Names"
    MOVE_NAMES = "Move Names"
    MOVE_FEEDBACK_PRIMARY = "Move Feedback (Primary)"
    DEBUG_STRINGS_DUNGEON_1 = "Debug Strings (Dungeon 1)"
    PORTRAIT_NAMES = "Portrait Names"
    DEBUG_STRINGS_DUNGEON_2 = "Debug Strings (Dungeon 2)"
    TEAM_TACTICS_MENU_STRINGS = "Team Tactics Menu Strings"
    DEBUG_STRINGS_PKMN_STORAGE = "Debug Strings (PKMN Storage)"
    POKEMON_NAMES = "Pokemon Names"
    ENGLISH_POKEMON_NAMES = "English Pokemon Names"
    POKEMON_CATEGORIES = "Pokemon Categories"
    DEMO_DUNGEON_STRINGS = "Demo Dungeon Strings"
    RECYCLE_SHOP_STRINGS = "Recycle Shop Strings"
    DUNGEON_ITEM_USAGE_BASIC = "Dungeon Item Usage (Basic)"
    DUNGEON_MENU_STRINGS_PRIMARY = "Dungeon Menu Strings (Primary)"
    ITEM_SHORT_DESCRIPTIONS = "Item Short Descriptions"
    DUNGEON_STATUS_EFFECT_STRINGS = "Dungeon Status Effect Strings"
    DUNGEON_MENU_STRINGS_DETAILS = "Dungeon Menu Strings (Details)"
    DUNGEON_MENU_STRINGS_SECONDARY = "Dungeon Menu Strings (Secondary)"
    KANGASKHAN_STORAGE_FILTER_STRINGS = "Kangaskhan Storage Filter Strings"
    DUNGEON_DEFEATED_DIALOG_STRINGS = "Dungeon Defeated Dialog Strings"
    DUNGEON_CLEARED_DIALOG_STRINGS = "Dungeon Cleared Dialog Strings"
    JOB_DEBRIEFING_RELATED_STRINGS_SECONDARY = "Job Debriefing Related Strings (Secondary)"
    DUNGEON_LEVEL_UP_DETAIL_STRINGS = "Dungeon Level Up Detail Strings"
    POKEMON_HEALTHY_DIALOGUE = "Pokemon HEALTHY Dialogue"
    POKEMON_HALF_LIFE_DIALOGUE = "Pokemon HALF_LIFE Dialogue"
    POKEMON_PINCH_DIALOGUE = "Pokemon PINCH Dialogue"
    POKEMON_LEVEL_UP_DIALOGUE = "Pokemon LEVEL_UP Dialogue"
    POKEMON_WAIT_DIALOGUE = "Pokemon WAIT Dialogue"
    POKEMON_GROUND_WAIT_DIALOGUE = "Pokemon GROUND_WAIT Dialogue"
    TREASURE_BAG_FULL_STRINGS = "Treasure Bag Full Strings"
    NEW_RECRUIT_FULL_STRINGS = "New Recruit Full Strings"
    STORAGE_SPACE_FULL_STRINGS = "Storage Space Full Strings"
    DUNGEON_ITEM_ACTION_MENU_STRINGS = "Dungeon Item Action Menu Strings"
    GUMMI_FEEDBACK = "Gummi Feedback"
    DUNGEON_ITEM_PICKUP_MENU_STRINGS = "Dungeon Item Pickup Menu Strings"
    DEBUG_STRINGS_MESSAGE = "Debug Strings (Message)"
    STAFF_ROLL_1 = "Staff Roll 1"
    PERSONALITY_QUIZ_QUESTIONS = "Personality Quiz Questions"
    PERSONALITY_QUIZ_ANSWERS = "Personality Quiz Answers"
    PERSONALITY_QUIZ_RESULTS = "Personality Quiz Results"
    PERSONALITY_QUIZ_AURA = "Personality Quiz Aura"
    PARTNER_SELECTION_STRINGS = "Partner Selection Strings"
    NEW_GAME_WELCOME = "New Game Welcome"
    PERSONALITY_QUIZ_AURA_FINGER_MOVE = "Personality Quiz Aura Finger Move"
    PERSONALITY_QUIZ_DEBUG_BREAKDOWN = "Personality Quiz Debug (Breakdown)"
    FRIEND_RESCUE_MESSAGE_INPUT_STRINGS = "Friend Rescue Message Input Strings"
    DEBUG_STRINGS_CHECKS = "Debug Strings (Checks)"
    KECLEON_MARKET_STRINGS = "Kecleon Market Strings"
    DUSKULL_BANK_STRINGS = "Duskull Bank Strings"
    KANGASKHAN_STORAGE_STRINGS = "Kangaskhan Storage Strings"
    CHANSEY_DAY_CARE_STRINGS = "Chansey Day Care Strings"
    CROAGUNK_SWAP_SHOP_STRINGS = "Croagunk Swap Shop Strings"
    XATU_APPRAISAL_STRINGS = "Xatu Appraisal Strings"
    LUMINOUS_SPRING_STRINGS = "Luminous Spring Strings"
    DEBUG_STRINGS_TRIGGERS = "Debug Strings (Triggers)"
    DIARY_STRINGS = "Diary Strings"
    WIRELESS_CONNECTION_STRINGS = "Wireless Connection Strings"
    FRIEND_CODE_STRINGS = "Friend Code Strings"
    EMAIL_STRINGS = "Email Strings"
    WIFI_CONNECTION_STRINGS = "Wi-fi Connection Strings"
    WONDER_MAIL_S_STRINGS = "Wonder Mail S Strings"
    DEBUG_STRINGS_BULLETIN_1 = "Debug Strings (Bulletin 1)"
    MISSION_BOARD_STRINGS = "Mission Board Strings"
    SOS_MAIL_STRINGS = "SOS Mail Strings"
    MISSION_TITLE_SET_PHRASES = "Mission Title Set Phrases"
    MISSION_DESCRIPTION_SET_PHRASES = "Mission Description Set Phrases"
    MISSION_DETAIL_STRINGS = "Mission Detail Strings"
    MISSION_OBJECTIVE_STRINGS = "Mission Objective Strings"
    DEBUG_STRINGS_MISSION = "Debug Strings (Mission)"
    DEBUG_STRINGS_BULLETIN_2 = "Debug Strings (Bulletin 2)"
    GAME_TRADE_STRINGS = "Game Trade Strings"
    SPINDAS_JUICE_BAR_STRINGS = "Spinda's Juice Bar Strings"
    DEBUG_STRINGS_PARAMETERS = "Debug Strings (Parameters)"
    EXCLUSIVE_ITEMS_STRINGS = "Exclusive Items Strings"
    STAFF_ROLL_3 = "Staff Roll 3"
    STAFF_ROLL_2 = "Staff Roll 2"
    LEVEL_UP_STRINGS = "Level Up Strings"
    DEBUG_STRINGS_MAIL = "Debug Strings (Mail)"
    FRIEND_RESCUE_SET_PHRASES = "Friend Rescue Set Phrases"
    CHIMECHO_ASSEMBLY_STRINGS = "Chimecho Assembly Strings"
    ELECTIVIRE_LINK_SHOP_STRINGS = "Electivire Link Shop Strings"
    PERSONALITY_QUIZ_DEBUG_COLORED = "Personality Quiz Debug (Colored)"
    SENTRY_DUTY_STRINGS = "Sentry Duty Strings"
    SENTRY_DUTY_HINTS = "Sentry Duty Hints"
    DEBUG_STRINGS_NAME = "Debug Strings (Name)"
    WEATHER_NAMES = "Weather Names"
    TACTICS_NAMES = "Tactics Names"
    TACTICS_DESCRIPTIONS = "Tactics Descriptions"
    IQ_SKILLS_NAMES = "IQ Skills Names"
    IQ_SKILLS_DESCRIPTIONS = "IQ Skills Descriptions"
    ALWAYS_HIT_NO_DAMAGE_STRINGS = "Always Hit/No Damage Strings"
    MOVE_DESCRIPTIONS = "Move Descriptions"
    ITEM_LONG_DESCRIPTIONS = "Item Long Descriptions"
    TRAP_NAMES = "Trap Names"
    TRAP_DESCRIPTIONS = "Trap Descriptions"
    STATUS_NAMES_AND_DESCRIPTIONS = "Status Names and Descriptions"
    AUXILIARY_MOVE_DESCRIPTIONS = "Auxiliary Move Descriptions"
    FLOORWIDE_STATUS = "Floor-Wide Status"
    TYPE_NAMES = "Type Names"
    ABILITY_NAMES = "Ability Names"
    ABILITY_DESCRIPTIONS = "Ability Descriptions"
    MOVE_TARGETS_STRINGS = "Move Targets Strings"
    ACCURACY_POWER_STARS_RATINGS = "Accuracy/Power Stars Ratings"
    GAME_AND_DUNGEON_HINTS = "Game and Dungeon Hints"
    ADVENTURE_LOG_ENTRIES = "Adventure Log Entries"
    SPECIAL_MISSION_STRINGS = "Special Mission Strings"


class PMD2StringBlocks:
    NA = _LiteralPMD2StringBlocksNA
    EU = _LiteralPMD2StringBlocksEU
    JP = _LiteralPMD2StringBlocksJP




class LiteralPMD2Binaries(Enum):
    '''
    An enum that allows for literal reference to the IDs of the various arm9 overlays (and the arm9 themselves), 
    as well as a description on each one for convenience (so I don't keep forgetting which is which)
    '''
    ARM9 = -1
    '''
    From pmdsky-debug:
    >  "The main ARM9 binary.
    
    > This is the main binary that gets loaded when the game is launched, and contains the core code that runs the game, low level facilities such as memory allocation, compression, other external dependencies (such as linked libraries), and the functions and tables necessary to load overlays and dispatch execution to them.
    
    > Speaking generally, this is the program run by the Nintendo DS's main ARM946E-S CPU, which handles all gameplay mechanisms and graphics rendering."
    '''
    OVERLAY_00 = 0
    '''
    From pmdsky-debug:
    > "Contains supporting data and code related to the Top Menu, as well as core networking functions.
    
    > This is loaded together with overlay 1 while in the Top Menu. Since it's in overlay group 2 (together with overlay 10, which is another "data" overlay), this overlay probably plays a similar role. It mentions several files from the BACK folder that are known backgrounds for the Top Menu."
    '''
    OVERLAY_01 = 1
    '''
    From pmdsky-debug:
    > "Likely controls the top menu.
        
    > This is loaded together with overlay 0 while in the top menu. Since it's in overlay group 1 (together with other "main" overlays like overlay 11 and overlay 29), this is probably the controller.
        
    > Seems to contain code related to Wi-Fi rescue. It mentions several files from the GROUND and BACK folders."
    '''
    OVERLAY_02 = 2
    '''
    From pmdsky-debug:
    > "Controls the Nintendo WFC Settings interface, accessed from the top menu (Other > Nintendo WFC > Nintendo WFC Settings). Contains code for Nintendo Wi-Fi setup."
    '''
    OVERLAY_03 = 3
    '''
    From pmdsky-debug:
    > "Controls the Friend Rescue submenu within the top menu."
    '''
    OVERLAY_04 = 4
    '''
    From pmdsky-debug:
    > "Controls the Trade Items submenu within the top menu."
    '''
    OVERLAY_05 = 5
    '''
    From pmdsky-debug:
    > "Controls the Trade Team submenu within the top menu."
    '''
    OVERLAY_06 = 6
    '''
    From pmdsky-debug:
    > "Controls the Wonder Mail S submenu within the top menu."
    '''
    OVERLAY_07 = 7
    '''
    From pmdsky-debug: 
    > "Controls the Nintendo WFC submenu within the top menu (under \"Other\")."
    '''
    OVERLAY_08 = 8
    '''
    From pmdsky-debug:
    > "Controls the Send Demo Dungeon submenu within the top menu (under \"Other\")."
    '''
    OVERLAY_09 = 9
    '''
    From pmdsky-debug:
    > "Controls the Sky Jukebox."
    '''
    OVERLAY_10 = 10
    '''
    From pmdsky-debug:
    > "Appears to be used both during ground mode and dungeon mode. With dungeon mode, whereas overlay 29 contains the main dungeon engine, this overlay seems to contain routines and data for dungeon mechanics."
    '''
    OVERLAY_11 = 11
    '''
    From pmdsky-debug:
    > "The script engine.
    
    > This is the "main" overlay of ground mode. The script engine is what runs the ground mode scripts contained in the SCRIPT folder, which are written in a custom scripting language. These scripts encode things like cutscenes, screen transitions, ground mode events, and tons of other things related to ground mode."
    '''
    OVERLAY_12 = 12
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    OVERLAY_13 = 13
    '''
    From pmdsky-debug:
    > "Controls the personality test, including the available partners and playable Pokémon. The actual personality test questions are stored in the MESSAGE folder."
    '''
    OVERLAY_14 = 14
    '''
    From pmdsky-debug:
    > "Runs the sentry duty minigame."
    '''
    OVERLAY_15 = 15
    '''
    From pmdsky-debug:
    > "Controls the Duskull Bank."
    '''
    OVERLAY_16 = 16
    '''
    From pmdsky-debug:
    > "Controls Luminous Spring."
    '''
    OVERLAY_17 = 17
    '''
    From pmdsky-debug:
    > "Controls the Chimecho Assembly."
    '''
    OVERLAY_18 = 18
    # I spent days reverse-engineering large swaths of this one myself for something in my ROM-hack.
    # my old nemesis.....
    '''
    From pmdsky-debug:
    > "Controls the Electivire Link Shop."
    '''
    OVERLAY_19 = 19
    '''
    From pmdsky-debug:
    > "Controls Spinda's Juice Bar."
    '''
    OVERLAY_20 = 20
    '''
    From pmdsky-debug:
    > "Controls the Recycle Shop."
    '''
    OVERLAY_21 = 21
    '''
    From pmdsky-debug:
    > "Controls the Croagunk Swap Shop."
    '''
    OVERLAY_22 = 22
    '''
    From pmdsky-debug:
    > "Controls the Kecleon Shop in Treasure Town."
    '''
    OVERLAY_23 = 23
    '''
    From pmdsky-debug:
    > "Controls Kangaskhan Storage (both in Treasure Town and via Kangaskhan Rocks)."
    '''
    OVERLAY_24 = 24
    '''
    From pmdsky-debug:
    > "Controls the Chansey Day Care."
    '''
    OVERLAY_25 = 25
    '''
    From pmdsky-debug:
    > "Controls Xatu Appraisal."
    '''
    OVERLAY_26 = 26
    '''
    From pmdsky-debug:
    > "Related to mission completion. It's loaded when the dungeon completion summary is shown upon exiting a dungeon and during the cutscenes where you collect mission rewards from clients. May also be related to preparing for dungeon entry."
    '''
    OVERLAY_27 = 27
    '''
    From pmdsky-debug:
    > "Controls the special episode item discard menu."
    '''
    OVERLAY_28 = 28
    '''
    From pmdsky-debug:
    > "Controls the staff credits sequence."
    '''
    OVERLAY_29 = 29
    '''
    From pmdsky-debug:
    > "The dungeon engine.
    
    > This is the "main" overlay of dungeon mode. It controls most things that happen in a Mystery Dungeon, such as dungeon layout generation, dungeon menus, enemy AI, and generally just running each turn while within a dungeon."
    '''
    OVERLAY_30 = 30
    '''
    From pmdsky-debug:
    > "Controls quicksaving in dungeons."
    '''
    OVERLAY_31 = 31
    '''
    From pmdsky-debug:
    > "Controls the dungeon menu (during dungeon mode)."
    '''
    OVERLAY_32 = 32
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    OVERLAY_33 = 33
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    OVERLAY_34 = 34
    '''
    From pmdsky-debug:
    > "Related to launching the game.
    
    > There are mention in the strings of logos like the ESRB logo. This only seems to be loaded during the ESRB rating splash screen, so this is likely the sole purpose of this overlay."
    '''
    OVERLAY_35 = 35
    '''
    From pmdsky-debug:
    > "Unused; all zeroes."
    '''
    
