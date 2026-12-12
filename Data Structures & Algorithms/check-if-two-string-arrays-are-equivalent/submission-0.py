class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        wordone = "".join(word1)
        wordtwo = "".join(word2)
        return wordone == wordtwo
