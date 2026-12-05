class Solution:

    def encode(self, strs: List[str]) -> str:
        #"hello" "world"
        encoded=""
        for s in strs:
            encoded+="|"
            encoded+="-".join(str(ord(ch)) for ch in s)
        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        words=s.split("|")
        words=words[1:]
        decoded_words=[]
        for w in words:
            chars=w.split("-")
            decoded_word=""
            for ch in chars:
                if ch:
                    decoded_word+=chr(int(ch))
                else:
                    break
            decoded_words.append(decoded_word)
        return decoded_words
            
            
