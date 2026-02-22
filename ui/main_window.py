from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QFileDialog,
    QMessageBox,
)
from PySide6.QtGui import QAction
from PySide6.QtCore import Qt

from ui.canvas_widget import CanvasWidget
from engine.image_model import ImageModel
from util.file_manager import FileManager


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Fantasy Map Maker")
        self.resize(1200, 800)

        self.image_model = None
        self.file_manager = FileManager()

        self._create_menu()
        self._create_central_widget()

    def _create_menu(self):
        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")

        new_action = QAction("New Map", self)
        new_action.triggered.connect(self.new_map)
        file_menu.addAction(new_action)

        save_action = QAction("Save PNG", self)
        save_action.triggered.connect(self.save_png)
        file_menu.addAction(save_action)

    def _create_central_widget(self):
        self.canvas = CanvasWidget()
        self.setCentralWidget(self.canvas)

    def new_map(self):
        # For now: hardcode dimensions (we'll add dialog next)
        width, height = 800, 600

        self.image_model = ImageModel(width, height)
        self.canvas.set_image(self.image_model.get_qimage())

    def save_png(self):
        if not self.image_model:
            QMessageBox.warning(self, "No Map", "Create a map first.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save PNG",
            "",
            "PNG Files (*.png)"
        )

        if file_path:
            self.file_manager.save_png(file_path, self.image_model)
