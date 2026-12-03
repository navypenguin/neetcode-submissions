class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ''
        for c in strs:
            encoded_string += c
            encoded_string += 'π'
        return encoded_string



    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        word = ''
        for c in s:
            if c == 'π':
                decoded_strs.append(word)
                word = ''
            else:
                word += c

        return decoded_strs
