class FileManager:
    def save_png(self, file_path, image_model):
        qimage = image_model.get_qimage()
        qimage.save(file_path, "PNG")
