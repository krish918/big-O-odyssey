# Length Based encoding and decoding; O(M * N)
class Solution:

    def encode(self, strs: List[str]) -> str:
        # Store each string as a single concatenated string with '<len>#' as prefix for each string 
        return "".join(f"{len(st)}#{st}" for st in strs)

    def decode(self, s: str) -> List[str]:
        decoded: List[str] = []
        
        prev_str_end: int = 0
        idx: int = 0

        # Run through whole encoded string
        while idx < len(s):
            if s[idx] == '#':
                # Once `#` is encountered, get embedded length of string which starts after the # marker
                # Length is embedded in indices before the # marker, starting from the previous string's end index
                curr_str_len = int(s[prev_str_end:idx])

                # Update the current string's end index
                curr_str_end = idx + curr_str_len + 1

                # Add the current identified string in final results list of decoded strings
                decoded.append(s[idx + 1:curr_str_end])

                # Move forward by the length of current string; also update the prev_str_end for next iteration 
                idx = prev_str_end = curr_str_end
            else:
                idx = idx + 1
        
        return decoded
