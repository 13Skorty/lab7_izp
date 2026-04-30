def calculate_attendance_report(records):
    """
    Формує звіт відвідуваності студентів

    >>> records = [
    ...     {"name": "Іван", "date": "2026-04-01", "status": "present"},
    ...     {"name": "Іван", "date": "2026-04-02", "status": "absent"},
    ...     {"name": "Марія", "date": "2026-04-01", "status": "present"},
    ... ]
    >>> result = calculate_attendance_report(records)
    >>> result["Іван"]["absences"]
    1
    >>> result["Іван"]["attendance_percent"]
    50.0
    >>> result["Марія"]["attendance_percent"]
    100.0
    >>> calculate_attendance_report([])
    {}
    """
    report = {}

    for record in records:
        name = record["name"]
        status = record["status"]

        if name not in report:
            report[name] = {
                "total": 0,
                "absences": 0,
                "attendance_percent": 0
            }

        report[name]["total"] += 1

        if status == "absent":
            report[name]["absences"] += 1

    for name, data in report.items():
        attended = data["total"] - data["absences"]
        data["attendance_percent"] = round(
            attended / data["total"] * 100,
            2
        )

    return report


def main():
    records = [
        {"name": "Іван", "date": "2026-04-01", "status": "present"},
        {"name": "Іван", "date": "2026-04-02", "status": "absent"},
        {"name": "Марія", "date": "2026-04-01", "status": "present"},
        {"name": "Олег", "date": "2026-04-01", "status": "absent"},
    ]

    report = calculate_attendance_report(records)

    print("Звіт відвідуваності студентів:")
    for name, data in report.items():
        print(
            f"{name}: пропуски - {data['absences']}, "
            f"відвідуваність - {data['attendance_percent']}%"
        )


if __name__ == "__main__":
    main()
