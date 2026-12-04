
from schedule import Schedule


def display_courses(courses):
    if not courses:
        print("No matching courses found.")
        return


    print()
    print(
        f"{'Subject':<10}{'Catalog':<10}{'Section':<10}"
        f"{'Component':<12}{'Session':<10}{'Units':<8}"
        f"{'Enrolled':<12}{'Capacity':<10}Instructor"
    )


    print("-" * 100)

    for course in courses:
        print(course.format_row())

    print(f"\nTotal results: {len(courses)}")


def get_search_fields():
    subject = input("Subject (leave blank to skip): ")
    catalog = input("Catalog (leave blank to skip): ")
    section = input("Section (leave blank to skip): ")

    return subject, catalog, section


def main():

    schedule = Schedule()

    if not schedule.load_csv("courses.csv"):
        print("Could not start the program.")
        return

    print("Course data loaded.")

    while True:
        print("\nCOURSE SCHEDULE SYSTEM")
        print("1. Display the full schedule")
        print("2. Find a course section by full key")
        print("3. Search by any combination of key fields")
        print("4. Search by instructor surname")
        print("5. Search by key fields AND instructor surname")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        elif choice == "1":
            display_courses(schedule.get_all_entries())

        elif choice == "2":
            subject = input("Subject: ")
            catalog = input("Catalog: ")
            section = input("Section: ")

            if not all((subject.strip(), catalog.strip(), section.strip())):
                print("Please enter all three fields.")
                continue

            course = schedule.get_section(subject, catalog, section)
            display_courses([course] if course else [])

        elif choice == "3":
            subject, catalog, section = get_search_fields()

            try:
                results = schedule.search(subject, catalog, section)
                display_courses(results)
            except ValueError as error:
                print(error)

        elif choice == "4":
            instructor = input("Instructor surname: ")

            try:
                results = schedule.search(instructor=instructor)
                display_courses(results)
            except ValueError as error:
                print(error)

        elif choice == "5":
            subject, catalog, section = get_search_fields()
            instructor = input("Instructor surname (leave blank to skip): ")

            try:
                results = schedule.search(
                    subject, catalog, section, instructor
                )
                display_courses(results)
            except ValueError as error:
                print(error)

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
