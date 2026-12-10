class Solution:
    def numMovesStones(self, a: int, b: int, c: int) -> List[int]:

        a, b, c = sorted([a, b, c])

        x = b - a
        y = c - b

        maximum = x + y - 2

        if x == 1 and y == 1:
            minimum = 0
        elif x <= 2 or y <= 2:
            minimum = 1
        else:
            minimum = 2

        return [minimum, maximum]
        