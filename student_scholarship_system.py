"""
Task 1: Student Scholarship Eligibility System
Topic : Conditional statements (if, elif, else)

Checks whether a student qualifies for a university scholarship based on
marks, attendance and monthly family income.
"""

# Eligibility thresholds (kept as constants so rules are easy to change)
MIN_MARKS = 80
MIN_ATTENDANCE = 85
MAX_INCOME = 50000
FULL_SCHOLARSHIP_MARKS = 90


def read_name():
    """Keep asking until the user enters a non-empty name."""
    while True:
        name = input("Enter student name: ").strip()
        if name == "":
            print("  Error: name cannot be empty.")
        else:
            return name


def read_number(prompt, minimum=None, maximum=None):
    """Read a number; reject text and values outside [minimum, maximum]."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: please enter a valid number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Error: value cannot be less than {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Error: value cannot be more than {maximum}.")
        else:
            return value


def evaluate_scholarship(marks, attendance, income):
    """
    Apply the eligibility rules.
    Returns (eligible, scholarship_type, reasons).
    """
    reasons = []

    # Collect every rule that fails so ALL reasons can be shown
    if marks < MIN_MARKS:
        reasons.append(f"Marks {marks}% are below the required {MIN_MARKS}%")
    if attendance < MIN_ATTENDANCE:
        reasons.append(
            f"Attendance {attendance}% is below the required {MIN_ATTENDANCE}%")
    if income > MAX_INCOME:
        reasons.append(
            f"Family income Rs. {income:,.2f} exceeds the limit of Rs. {MAX_INCOME:,}")

    if reasons:
        return False, "None", reasons

    # Eligible: decide the type of scholarship
    if marks >= FULL_SCHOLARSHIP_MARKS:
        return True, "Full Scholarship", reasons
    elif marks >= MIN_MARKS:
        return True, "Partial Scholarship", reasons
    else:  # unreachable, kept as a safe default
        return False, "None", reasons


def print_report(name, marks, attendance, income, eligible, scholarship, reasons):
    """Print the complete evaluation report."""
    print("\n" + "=" * 46)
    print("      SCHOLARSHIP EVALUATION REPORT")
    print("=" * 46)
    print(f"Student Name      : {name}")
    print(f"Marks             : {marks}%")
    print(f"Attendance        : {attendance}%")
    print(f"Monthly Income    : Rs. {income:,.2f}")
    print("-" * 46)
    if eligible:
        print("Eligibility       : ELIGIBLE")
        print(f"Scholarship Type  : {scholarship}")
    else:
        print("Eligibility       : NOT ELIGIBLE")
        print("Reason(s):")
        for number, reason in enumerate(reasons, start=1):
            print(f"  {number}. {reason}")
    print("=" * 46)


def main():
    print("=== Student Scholarship Eligibility System ===\n")
    name = read_name()
    marks = read_number("Enter marks (%) [0-100]: ", 0, 100)
    attendance = read_number("Enter attendance (%) [0-100]: ", 0, 100)
    income = read_number("Enter monthly family income (Rs.): ", minimum=0)

    eligible, scholarship, reasons = evaluate_scholarship(marks, attendance, income)
    print_report(name, marks, attendance, income, eligible, scholarship, reasons)


if __name__ == "__main__":
    main()
