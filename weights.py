import numpy as np

one = np.array([[1, 0, 0],
                [1, 0, 0],
                [1, 1, 1]])

weights = np.array([[-1, 1, -1],
                    [-1, 1, -1],
                    [-1, 1, -1]])

score = np.sum(one * weights)
print(score)