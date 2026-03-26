class string():
    def __init__(self, word : str):
        self.word = word
    def reverse(self):
        return self.word[::-1]
    def capitalize(self):
        return self.word.capitalize()
    def upperCase(self):
        return self.word.upper()
    def lower(self):
        return self.word.lower()

word = string("Afif")
print(word.reverse())
print(word.capitalize())
print(word.upperCase())
print(word.lower())