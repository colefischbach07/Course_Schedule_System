
import csv
from schedule_item import ScheduleItem



class Schedule:
    def __init__(self):
        self._courses = {}

    def add_entry(self, item):
        key = item.get_key()

        if key in self._courses:
            print(f"Duplicate course skipped: {key}")
            return False

        self._courses[key] = item
        return True

    def load_csv(self, path):
        required = {
            "Subject", "Catalog", "Section", "Component",
            "Session", "Units", "TotEnrl", "CapEnrl",
            "Instructor"
        }



        try:
            with open(path, "r", encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file)

                if not required.issubset(reader.fieldnames or []):
                    raise ValueError("CSV is missing required columns.")

                for row_number, row in enumerate(reader, start=2):
                    try:
                        if any(not row[field] or not row[field].strip()
                               for field in required):
                            raise ValueError("Missing required value")

                        item = ScheduleItem(
                            subject=row["Subject"],
                            catalog=row["Catalog"],
                            section=row["Section"],
                            component=row["Component"],
                            session=row["Session"],
                            units=int(row["Units"]),
                            total_enrollment=int(row["TotEnrl"]),
                            capacity=int(row["CapEnrl"]),
                            instructor=row["Instructor"]
                        )

                        self.add_entry(item)

                    except (ValueError, TypeError) as error:
                        print(f"Skipping row {row_number}: {error}")



        except FileNotFoundError:
            print(f"File not found: {path}")
            return False


        except (OSError, ValueError) as error:
            print(f"Could not load CSV: {error}")
            return False

        return True



    def get_section(self, subject, catalog, section):
        key = (
            subject.strip().upper(),
            catalog.strip(),
            section.strip().upper()
        )
        return self._courses.get(key)



    def get_all_entries(self):
        return sorted(
            self._courses.values(),
            key=lambda item: (
                item.subject.upper(),
                item.catalog,
                item.section.upper(),
                item.instructor.casefold()
            )
        )



    def search(self, subject="", catalog="", section="", instructor=""):
        subject = subject.strip().upper()
        catalog = catalog.strip()
        section = section.strip().upper()
        instructor = instructor.strip().casefold()

        if not any((subject, catalog, section, instructor)):
            raise ValueError("Enter at least one search field.")

        results = []

        for item in self._courses.values():
            surname = item.instructor.split(",", 1)[0].strip().casefold()
            key = item.get_key()

            if subject and key[0] != subject:
                continue
            if catalog and key[1] != catalog:
                continue
            if section and key[2] != section:
                continue
            if instructor and surname != instructor:
                continue

            results.append(item)



        return sorted(
            results,
            key=lambda item: (
                item.subject.upper(),
                item.catalog,
                item.section.upper(),
                item.instructor.casefold()
            )
        )
