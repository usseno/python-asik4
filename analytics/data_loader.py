import csv


class DataLoader:

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("\nLoading data...")

        try:
            with open(self.filename, encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.students = list(reader)

            print("Data loaded successfully:", len(self.students), "students")

        except FileNotFoundError:
            print("Error: file not found")

        return self.students

    def preview(self, n=5):
        print("\nFirst", n, "rows:")
        print("-" * 30)

        for i in range(n):
            student = self.students[i]
            print(
                student["student_id"],
                "|",
                student["age"],
                "|",
                student["gender"],
                "|",
                student["country"],
                "| GPA:",
                student["GPA"]
            )

        print("-" * 30)