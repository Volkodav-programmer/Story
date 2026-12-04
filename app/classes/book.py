from .part import Part
from ..modules import conditions, actions
import json

class Book:
    def __init__(self, path_to_text, path_to_roadmap):
        self.parts = self.extract_parts(path_to_text, path_to_roadmap)

    def extract_parts(self, path_to_file, path_to_roadmap):
        parts = {}

        with open(path_to_file, "r", encoding="utf-8") as story_text_file:
            lines = story_text_file.readlines()

            part_number = self.extract_number(lines[0])
            content = ""

            for i in range(1, len(lines)):
                line = lines[i]
                # cleaned_line = line.strip()
                if "#" in line:
                    parts[part_number] = Part(part_number, content)
                    content = ""
                    part_number = self.extract_number(line)
                    continue

                if line.startswith(">"):
                    line = line[line.find("|") + 1:]

                if not line.strip():
                    continue

                content += line

            parts[part_number] = Part(part_number, content)

        with open(path_to_roadmap, "r", encoding="utf-8") as road_map:
            self.assign_next_parts(
                json.load(road_map),
                parts
            )
        return parts

    def assign_next_parts(self, road_map: dict, parts:dict):
        #Assign constant pathes
        for path in road_map["pathes"]:
            for i in range(len(path) - 1):
                parts[path[i]].next_parts.append(parts[path[i + 1]])

        #Assign user choices
        for part, choices in road_map["user_choice"].items():
            parts[int(part)].next_parts.extend(choices)

        #Assign conditions
        for part, condition in road_map["conditions"].items():
            parts[int(part)].condition = getattr(conditions, condition)

        #Assign additional actions
        for part, action in road_map["actions"].items():
            parts[int(part)].actions = getattr(actions, action)
        
        

    def find_part(self, part_number):
        return self.parts[part_number]   

    def extract_number(self, line : str):
        result = ""
        for i in range(len(line) - 1):
            if line[i].isnumeric():
                result += line[i]

            if len(result) > 0 and not line[i + 1].isnumeric():
                return int(result)
        
        return int(result + line[-1])


