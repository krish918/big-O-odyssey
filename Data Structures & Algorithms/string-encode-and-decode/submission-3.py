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

        # Decode the string by first splitting the string of ascii values by '$' 
        # Then, splitting each ascii value by '#' and get the corresponding character for them and rejoining as string
        decoded_list = ["".join(chr(int(s)) for s in st.split('#') if len(s) != 0) for st in s.split("$")]
        return decoded_list
