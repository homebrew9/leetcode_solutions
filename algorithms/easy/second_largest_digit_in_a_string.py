class Solution:
    def secondHighest(self, s: str) -> int:
        largest, second_largest = -1, -1
        for ch in s:
            if ch.isdigit():
                i = int(ch)
                if i > largest:
                    second_largest = largest
                    largest = i
                elif second_largest < i < largest:
                    second_largest = i
        return second_largest

# Main section
for s in [
            'dfa12321afd',
            'abc1111',
            '194',
            '194194aa7bb',
            'xyz',
         ]:
    print(f's = {s}')
    sol = Solution()
    r = sol.secondHighest(s)
    print(f'r = {r}')
    print('========================================')





















