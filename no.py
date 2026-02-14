class No:
    def __init__(self, word):
        self.word = word
        self.lines = []
        self.left = None
        self.right = None
        self.height = 1

    def add_line(self, line):
        if line not in self.lines:
            self.lines.append(line)

    def remove_line(self, line):
        if line in self.lines:
            self.lines.remove(line)
        return len(self.lines) == 0
