from .classes.book import Book
from .classes.config import Config
from .classes.reader import Reader
from .classes.character import Charackter

CONFIG_PATH = "app\config.json"

def show_part_structure(parts):
    for part in parts.values():
        print(part, part.next_parts, sep="---")

def main():
    config = Config("app\config.json")
    book = Book(config.path_to_txt, config.path_to_roadmap)
    character = Charackter()

    reader = Reader(book, character)
    reader.read()

if __name__ == "__main__":
    main()