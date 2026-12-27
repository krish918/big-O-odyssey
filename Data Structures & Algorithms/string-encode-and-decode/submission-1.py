# NaiveSolution
class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded: str = ""
        for st in strs:
            for char in st:
                encoded = encoded + ("#" + str(ord(char))) # Adding a divider char `#` w/ each encoded char
            encoded = encoded + "$"    # Adding a special char at the end of every string
        return encoded
        

    def decode(self, s: str) -> List[str]:
        decoded: List[str] = []
        
        if len(s) == 0:
            # There were no strings in the original list of strings
            return decoded

        # remove the trailing `$` to have correct number of strings as in original list after splitting
        encoded: str = s[:-1]

        # Split the whole encoded string on the basis of special char at the end of each orig string
        strings_in_s: List[str] = encoded.split('$')

        for st in strings_in_s:
            decoded_chars = [chr(int(s)) for s in st.split('#') if len(s) != 0]
            decoded_word = "".join(decoded_chars)
            decoded.append(decoded_word)

        return decoded
