class StringReverse:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return self.reverse_words()

    def reverse_words(self):
        words = self.text.split()
        reversed_words = ' '.join(reversed(words))
        return reversed_words

s = StringReverse(input("Type a sentence."))
print(s)