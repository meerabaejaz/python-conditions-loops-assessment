# Python Conditions and Loops Assessment

## 1. Project Title and Overview
This project contains two console programs written in Python:

1. **Student Scholarship Eligibility System** – practises conditional statements (`if`, `elif`, `else`).
2. **Smart Pharmacy Inventory and Sales System** – practises loops (`for`, `range()`), counters and accumulators.

Both programs validate user input and never crash on invalid values.

```
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

## 2. Description of Both Programs

### Program 1 – `student_scholarship_system.py`
Asks for the student's name, marks (%), attendance (%) and monthly family income.

* **Validation:** name must not be empty; marks and attendance must be numbers between 0 and 100; income must be a number and not negative. Invalid entries are re-asked.
* **Eligibility rules:** marks ≥ 80, attendance ≥ 85, income ≤ Rs. 50,000.
* **Result:** marks ≥ 90 → *Full Scholarship*; marks 80–89 → *Partial Scholarship*.
* **If not eligible:** every failed rule is listed as a separate reason.
* Prints a complete evaluation report.

### Program 2 – `pharmacy_inventory_system.py`
Asks how many medicines to process, then uses a `for` loop with `range()` to handle each one.

* Asks for medicine name, stock, price per unit and quantity sold.
* Rejects a quantity sold greater than available stock (asks again).
* Calculates sale amount (`quantity × price`) and remaining stock (`stock − quantity`).
* Shows a **low-stock warning** if remaining stock is below 10.
* `total_revenue` is an **accumulator**; `restock_count` is a **counter**.
* Final report: medicines processed, total revenue, medicines needing restock (plus their names).

## 3. Python Concepts Used
* Variables and constants, `input()`, `print()`, f-strings
* Arithmetic operators (`*`, `-`, `+=`)
* Comparison and logical operators
* Conditional statements: `if`, `elif`, `else`
* Loops: `for` with `range()`, `while` for input validation, `break`, `continue`
* Counters and accumulators
* Lists (reasons list, restock list) and `enumerate()`
* Functions and `return` values
* Exception handling: `try` / `except ValueError`
* `if __name__ == "__main__":` entry point

## 4. How to Run
Requires Python 3.6 or newer.

```bash
git clone https://github.com/<your-username>/python-conditions-loops-assessment.git
cd python-conditions-loops-assessment

python student_scholarship_system.py
python pharmacy_inventory_system.py
```
(Use `python3` on Linux/macOS if `python` does not work.)

## 5. Sample Input and Output

### Program 1 – eligible student
```
Enter student name: Ayesha
Enter marks (%) [0-100]: 95
Enter attendance (%) [0-100]: 92
Enter monthly family income (Rs.): 40000

==============================================
      SCHOLARSHIP EVALUATION REPORT
==============================================
Student Name      : Ayesha
Marks             : 95.0%
Attendance        : 92.0%
Monthly Income    : Rs. 40,000.00
----------------------------------------------
Eligibility       : ELIGIBLE
Scholarship Type  : Full Scholarship
==============================================
```

### Program 1 – not eligible
```
Enter student name: Usman
Enter marks (%) [0-100]: 70
Enter attendance (%) [0-100]: 60
Enter monthly family income (Rs.): 80000

Eligibility       : NOT ELIGIBLE
Reason(s):
  1. Marks 70.0% are below the required 80%
  2. Attendance 60.0% is below the required 85%
  3. Family income Rs. 80,000.00 exceeds the limit of Rs. 50,000
```

### Program 2 – pharmacy
```
How many medicines to process? 3

--- Medicine 1 of 3 ---
  Medicine name: Panadol
  Current stock: 50
  Price per unit (Rs.): 20
  Quantity sold: 15
  Sale amount     : Rs. 300.00
  Remaining stock : 35

--- Medicine 2 of 3 ---
  Medicine name: Amoxil
  Current stock: 12
  Price per unit (Rs.): 150.5
  Quantity sold: 5
  Sale amount     : Rs. 752.50
  Remaining stock : 7
  WARNING: Low stock for Amoxil! Restock needed.

--- Medicine 3 of 3 ---
  Medicine name: Brufen
  Current stock: 8
  Price per unit (Rs.): 30
  Quantity sold: 8
  Sale amount     : Rs. 240.00
  Remaining stock : 0
  WARNING: Low stock for Brufen! Restock needed.

============================================
          DAILY PHARMACY REPORT
============================================
Medicines processed       : 3
Total revenue             : Rs. 1,292.50
Medicines needing restock : 2
Restock list              : Amoxil, Brufen
============================================
```

## 6. Unit Cases and Test Cases with Results

### Program 1 – Scholarship System
| ID | Input (name, marks, attendance, income) | Expected | Actual | Result |
|----|------------------------------------------|----------|--------|--------|
| S1 | Ayesha, 95, 92, 40000 | Eligible – Full Scholarship | Eligible – Full Scholarship | PASS |
| S2 | Bilal, 84, 88, 50000 | Eligible – Partial Scholarship | Eligible – Partial Scholarship | PASS |
| S3 | Usman, 70, 60, 80000 | Not eligible, 3 reasons | Not eligible, 3 reasons | PASS |
| S4 | Hina, 90, 85, 50000 (boundary values) | Eligible – Full Scholarship | Eligible – Full Scholarship | PASS |
| S5 | Zain, 79.9, 90, 10000 | Not eligible (marks only) | Not eligible (marks only) | PASS |
| S6 | Empty name, then "Sara" | Error, asks again | "name cannot be empty" | PASS |
| S7 | Marks "abc" | Error, asks again | "enter a valid number" | PASS |
| S8 | Marks 105 | Error, asks again | "cannot be more than 100" | PASS |
| S9 | Attendance -5 | Error, asks again | "cannot be less than 0" | PASS |
| S10 | Income -5 | Error, asks again | "cannot be less than 0" | PASS |

### Program 2 – Pharmacy System
| ID | Input | Expected | Actual | Result |
|----|-------|----------|--------|--------|
| P1 | 3 medicines (sample above) | Revenue 1292.50, restock 2 | Revenue 1292.50, restock 2 | PASS |
| P2 | Stock 25, price 100, sold 15 | Remaining 10, no warning (10 is not below 10) | Remaining 10, no warning | PASS |
| P3 | Quantity sold 25 with stock 20 | Error, asks again | "only 20 unit(s) in stock" | PASS |
| P4 | Number of medicines 0, then "xyz" | Error, asks again | Both rejected | PASS |
| P5 | Price -5, then "abc" | Error, asks again | Both rejected | PASS |
| P6 | Quantity "abc" | Error, asks again | "enter a whole number" | PASS |
| P7 | Empty medicine name | Error, asks again | "name cannot be empty" | PASS |
| P8 | Negative stock (-3) | Error, asks again | "must be at least 0" | PASS |
| P9 | Disprin: stock 20, price 5.5, sold 20; Vitamin C: stock 9, price 12, sold 9 | Revenue 218.00, restock 2 | Revenue 218.00, restock 2 | PASS |

**Overall: 19 / 19 test cases passed.**

## 7. Author Details
* **Name:** <Your Full Name>
* **Git UserName:** <your-github-username>
* **Email:** <your-email@example.com>
