
from dataclasses import dataclass


@dataclass
class ScheduleItem:
    subject: str
    catalog: str
    section: str
    component: str
    session: str
    units: int
    total_enrollment: int
    capacity: int
    instructor: str


    def get_key(self):
        return (
            self.subject.strip().upper(),
            self.catalog.strip(),
            self.section.strip().upper()
        )



    def format_row(self):
        return (
            f"{self.subject:<10}"
            f"{self.catalog:<10}"
            f"{self.section:<10}"
            f"{self.component:<12}"
            f"{self.session:<10}"
            f"{self.units:<8}"
            f"{self.total_enrollment:<12}"
            f"{self.capacity:<10}"
            f"{self.instructor}"
        )
