# Valid Anagram
# Given two strings s and t, return true if t is an anagram of s, and false otherwise.

# Example 1:
# Input: s = "anagram", t = "nagaram"
# Output: true

# Example 2:
# Input: s = "rat", t = "car"
# Output: false

class Solucion:
    def esAnagrama(self, s, t):
        return sorted(s) == sorted(t)


def main():
    s = "anagram"
    t = "nagaram"

    solucion = Solucion()

    resultado = solucion.esAnagrama(s, t)

    print(resultado)


if __name__ == "__main__":
    main()