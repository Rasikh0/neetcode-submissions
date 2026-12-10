class Solution:
    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            # write the length, a "#", then the string itself
            parts.append(str(len(s)) + "#" + s)
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0                                  # where the next length starts

        while i < len(s):
            # Part 1: find the "#" that ends the length number
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])

            # Part 2: the string is the next `length` characters after "#"
            word = s[j + 1 : j + 1 + length]
            result.append(word)

            # Part 3: jump past it to the next length
            i = j + 1 + length

        return result