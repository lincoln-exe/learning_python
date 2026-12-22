import numpy as np

pixels = np.array([0, 128, 255])
print(pixels * 2)
print(pixels / 255)
image = np.array([[255, 0, 0],
                  [255, 0, 0],
                  [255, 255, 255]])
print(image.shape)
print(image / 255)