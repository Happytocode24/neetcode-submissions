class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=[]
        for s in strs:
            enc_char=str(len(s))+"#"+s
            encoded.append(enc_char)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        # print(s)
        res = []
        i = 0

        while i < len(s):
            j = i

            # Find the delimiter
            while s[j] != "#":
                j += 1

            # Extract the length of the string
            length = int(s[i:j])

            # Extract the original string
            start = j + 1
            end = start + length

            res.append(s[start:end])

            # Move to the next encoded string
            i = end

        return res
