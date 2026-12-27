# NaiveSolution
class Solution:

    def encode(self, strs: List[str]) -> str:
        # Handle the corner case of having no string in list
        if len(strs) == 0:
            return '?'

        # separate each string by '$' and each ascii encoded char in the string by '#'
        encoded: str = "$".join("#".join(str(ord(ch)) for ch in st) for st in strs)
        return encoded
        

    def decode(self, s: str) -> List[str]:
        # if the original list was empty        
        if s == '?':
            return []

        decoded: List[str] = []
        for st in s.split('$'):
            decoded_word = "".join(chr(int(s)) for s in st.split('#') if len(s) != 0)
            decoded.append(decoded_word)

        return decoded
