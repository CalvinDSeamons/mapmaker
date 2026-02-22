from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter
from PySide6.QtCore import Qt


class CanvasWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.image = None

    def set_image(self, qimage):
        self.image = qimage
        self.update()

    def paintEvent(self, event):
        if not self.image:
            return

        painter = QPainter(self)
        painter.drawImage(0, 0, self.image)
