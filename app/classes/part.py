class Part:
    def __init__(self, number : int, content : str, actions = None, condition = None):
        self.number = number
        self.content = content
        self.actions = actions
        self.condition = condition
        self.next_parts = []

    def read(self, ch):
        if self.actions != None: 
            self.actions(ch)

        return self.content

    def assign_next_part(self, part: Part):
        self.next_parts.append(part)

    def __str__(self):
        return "Part Nr " + str(self.number)

    def __repr__(self):
        return str(self.number)

