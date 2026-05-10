class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class SleepAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        low_gpa = []
        high_gpa = []

        for student in self.students:
            sleep = float(student["sleep_hours"])
            gpa = float(student["GPA"])

            if sleep < 6:
                low_gpa.append(gpa)

            elif sleep >= 8:
                high_gpa.append(gpa)

        low_sleep = sum(low_gpa) / len(low_gpa) if low_gpa else 0
        high_sleep = sum(high_gpa) / len(high_gpa) if high_gpa else 0

        self.result = {
            "total_students": len(self.students),
            "low_sleep": round(low_sleep, 2),
            "high_sleep": round(high_sleep, 2),
            "gpa_difference": round(high_sleep - low_sleep, 2)
        }

    def print_results(self):
        print("==============================")
        print("SLEEP ANALYSIS REPORT")
        print("==============================")

        super().print_results()

        print("==============================")

    def __str__(self):
        return f"SleepAnalyser: Sleep Analysis, {len(self.students)} students"


class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = [float(student["GPA"]) for student in self.students]

        self.result = {
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": sum(1 for gpa in gpas if gpa > 3.5)
        }

    def print_results(self):
        print("==============================")
        print("GPA ANALYSIS REPORT")
        print("==============================")

        super().print_results()

        print("==============================")

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"