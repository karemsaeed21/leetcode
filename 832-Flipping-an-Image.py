class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        for i in range(len(image)):
            image[i].reverse()
        return [[1 - val for val in row] for row in image]
        