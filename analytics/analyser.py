class DataAnalyser:

    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented - use child class")

    def print_results(self):
        for key, value in self.result.items():
            print(key, ":", value)

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class CountryAnalyser(DataAnalyser):

    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        country_counts = {}

        for student in self.students:
            country = student["country"]

            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        sorted_countries = sorted(
            country_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )

        high_gpa = list(filter(lambda s: float(s["GPA"]) > 3.5, self.students))

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3": sorted_countries[:3],
            "all_countries": country_counts,
            "high_gpa_count": len(high_gpa)
        }

        return self.result

    def print_results(self):
        print("\n" + "=" * 30)
        print("COUNTRY ANALYSIS REPORT")
        print("=" * 30)

        print("Total students:", self.result["total_students"])
        print("Total countries:", self.result["total_countries"])

        print("\nTop 3 Countries:")
        for i, (country, count) in enumerate(self.result["top_3"]):
            print(i + 1, ".", country, ":", count)

        print("\nStudents with GPA > 3.5:", self.result["high_gpa_count"])
        print("=" * 30)

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"