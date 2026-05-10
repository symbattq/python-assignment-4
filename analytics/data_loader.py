import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        with open(self.filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            self.students = list(reader)

        print("Loaded students:", len(self.students))

    def preview(self, n=3):
        for student in self.students[:n]:
            print(student)