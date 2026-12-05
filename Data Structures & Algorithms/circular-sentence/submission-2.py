class Solution:
    def isCircularSentence(self, sentence: str) -> bool:

        if ' ' not in sentence:
            return sentence[0] == sentence[-1]

        back = forward = 0
        for i, char in enumerate(sentence):
            if char == ' ':
                back = sentence[i-1]
                forward = sentence[i+1]
                if back != forward:
                    return False
                if sentence[0] != sentence[-1]:
                    return False
        return True

