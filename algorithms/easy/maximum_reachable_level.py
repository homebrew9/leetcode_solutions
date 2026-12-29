class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 70:
            if t - fastRate < 0:
                break
            x += 1
            t -= fastRate
        while x < 100:
            if t - slowRate < 0:
                break
            x += 1
            t -= slowRate
        return x
    def maxLevel_1(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x < 70:
            delta = 70 - x
            if delta * fastRate <= t:
                x = 70
                t -= delta * fastRate
            else:
                factor = t // fastRate
                x += factor
                t -= factor * fastRate
        if t > 0 and x < 100:
            delta = 100 - x
            if delta * slowRate <= t:
                x = 100
                t -= delta * slowRate
            else:
                factor = t // slowRate
                x += factor
                t -= factor * slowRate
        return x
    def maxLevel_2(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        def do_reduction(x, t, rate, limit):
            delta = limit - x
            if delta * rate <= t:
                x = limit
                t -= delta * rate
            else:
                factor = t // rate
                x += factor
                t -= factor * rate
            return (x, t)
        if x < 70:
            x, t = do_reduction(x, t, fastRate, 70)
        if t > 0 and x < 100:
            x, t = do_reduction(x, t, slowRate, 100)
        return x
    def maxLevel_3(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        def do_reduction(x, t, rate, limit):
            delta = limit - x
            factor = delta if delta * rate <= t else t // rate
            x += factor
            t -= factor * rate
            return (x, t)
        if x < 70:
            x, t = do_reduction(x, t, fastRate, 70)
        if t > 0 and x < 100:
            x, t = do_reduction(x, t, slowRate, 100)
        return x

# Main section
for x, fastRate, slowRate, t in [
                                   (68, 2, 5, 9),
                                   (70, 2, 5, 12),
                                   (100, 77, 93, 910),
                                   (90, 87, 88, 970),
                                ]:
    print(f'x, fastRate, slowRate, t = {x}, {fastRate}, {slowRate}, {t}')
    sol = Solution()
    r = sol.maxLevel(x, fastRate, slowRate, t)
    r1 = sol.maxLevel_1(x, fastRate, slowRate, t)
    r2 = sol.maxLevel_2(x, fastRate, slowRate, t)
    r3 = sol.maxLevel_3(x, fastRate, slowRate, t)
    print(f'r  = {r}')
    print(f'r1 = {r1}')
    print(f'r2 = {r2}')
    print(f'r3 = {r3}')
    print('===================================')






















