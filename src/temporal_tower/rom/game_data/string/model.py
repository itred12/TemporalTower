from __future__ import annotations

from ..classdef import AbstractPMD2DataModel
from ...serialization import Pointer, NullTerminatedString, MemIterator

from .provider import TTStringsProvider
from skytemple_files.common.ppmdu_config.data import Pmd2Language


class StrModel(AbstractPMD2DataModel[TTStringsProvider]):
    '''
    A model for the `text_e|f|g|i|s|j.str` file type, which handles de/serialization of the text strings within the ROM.
    '''
    

    strings: list[NullTerminatedString]
    model_language: Pmd2Language
    
    
    def __init__(self, provider: TTStringsProvider, language: Pmd2Language) -> None:
        self.model_language = language
        super().__init__(provider)
        
    

    def __internal__from_bytes__(self, data: bytes):
        # While FileType.STR.deserialize() would work, for the sake of this project and my own learning,
        # I decided to piece together the means to make a deserializer of my own for it

        # From what I can gather of the existing deserializer in skytemple-files and my own knowledge of reverse-engineering the game,
        # the .str format is separated into two parts: 
        # the first part is an array of four-byte pointers that takes up the first half of the file, 
        # with each pointer leading to the beginning of its corrosponding string, and the last pointer being a pointer to the end of the file.
        # this means that the game can simply seek `4 * string_id` from the beginning of the file and then resolve the pointer found 
        # to get a given string at almost no additional cost as the string IDs get higher– just one single arithmetic operation.
        # it's awesome.


        self.strings = []

        iterator = MemIterator(data)

        file_size = len(data)
        current_ptr = Pointer(0)

        gathered_pointers: list[Pointer] = []

        while current_ptr < file_size:
            current_ptr = iterator.feed(Pointer) # type: ignore
            gathered_pointers.append(current_ptr)

        # The above loop will exit once we reach the pointer to the file's end
        # With all of that, we can now go through and resolve the pointers to each of their respective strings:

        for ptr in gathered_pointers:
            if ptr >= file_size:
                break

            string, data_consumed = NullTerminatedString.deserialize(data, ptr)
            self.strings.append(string)




    def __internal__to_bytes__(self) -> bytes:

        # To turn this back into bytes, we follow a similar process.

        # Start by making our pointers:

        # Every pointer is four bytes, and there will be one pointer for every string– plus one more for the end of the file
        string_bytes_start = (len(self.strings) + 1) * 4

        string_pointers: list[Pointer] = []
        string_pointers.append(Pointer(string_bytes_start))

        raw_strings_data = bytes()

        # We do it this way so we don't have to recompute len(raw_strings_data) every time,
        # which can probably add up with ~18000 strings of varying length
        strings_length = 0 


        # For every string, serialize it into its null-terminated form, make a pointer for it,
        # and add the string's data to the bytes object above, while also storing the pointer for later
        for string in self.strings:
            raw_string = string.serialize()
            strings_length += len(raw_string)
            string_pointers.append(Pointer(string_bytes_start + strings_length))

            raw_strings_data += raw_string

        # Now that we have all of our pointers, serialize them as well
        raw_pointers = bytes()
        for ptr in string_pointers:
            raw_pointers += ptr.serialize()

        # And return the file as it was– pointers first, then string data immediately following it
        return raw_pointers + raw_strings_data



    def __internal__save_bytes_to_rom__(self, data: bytes):
        self.parent_rom.setFileByName("MESSAGE/" + self.model_language.filename, data)



    def __internal__get_bytes_from_rom__(self) -> bytes:
        return self.parent_rom.getFileByName("MESSAGE/" + self.model_language.filename)






        
        
    