class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [0] * 101
        for x in bulbs:
            state[x] ^= 1
        return [i for i in range(1, 101) if state[i]]
