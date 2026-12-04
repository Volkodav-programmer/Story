import json

class Config:   
    def __init__(self, path):
        with open(path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    @property
    def path_to_txt(self):
        return self.data["PATH_TO_TXT"]

    @property
    def path_to_roadmap(self):
        return self.data["PATH_TO_ROADMAP"]
