from .book import Book
from .character import Charackter
from .part import Part;

import os

class Reader:
    def __init__(self, book: Book, character: Charackter, start_part = 1):
        self.book = book
        self.current_part : Part = book.find_part(start_part)
        self.character = character

    def read(self):
        while self.current_part.next_parts or self.current_part.condition:
            print(f"{self.current_part} -> {self.current_part.next_parts}")
            self.read_current()
        print("Thank you for reading")

    def choose(self, possible_answers:list):
        while True:
            user_input = input("Your choice: ")

            try: 
                user_input = int(user_input)
            except TypeError, ValueError: 
                print("Incorrect input. Try again")
            else:
                if user_input in possible_answers:
                    return user_input
                else:
                    print("Incorrect option. Try again")

    def read_current(self):
        print(self.current_part.read(self.character))
        if len(self.current_part.next_parts) == 1:
            self.current_part = self.current_part.next_parts[0]
            input()
        elif len(self.current_part.next_parts) > 1:
            self.current_part = self.book.find_part(self.choose(self.current_part.next_parts))
        elif (not self.current_part.next_parts and self.current_part.condition != None):
            self.current_part = self.book.find_part(self.current_part.condition(self.character))
            input()
        


