import os

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if os.path.exists(self.filename):
            print("File found:", self.filename)
            return True

        print("File not found:", self.filename)
        return False

    def create_output_folder(self):
        if not os.path.exists("output"):
            os.makedirs("output")