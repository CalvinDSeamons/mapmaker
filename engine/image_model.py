import numpy as np
from PySide6.QtGui import QImage


class ImageModel:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        # Create blank white image
        self.data = np.ones((height, width, 3), dtype=np.uint8) * 255

    def get_qimage(self):
        return QImage(
            self.data.data,
            self.width,
            self.height,
            3 * self.width,
            QImage.Format_RGB888
        )
