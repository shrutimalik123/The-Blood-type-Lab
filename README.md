# 🏥 The Blood-Type Lab - Emergency Room Sim

A medical logic game that challenges your understanding of the ABO and Rh blood group systems. As an ER doctor, you must make split-second decisions on blood transfusion safety. The game uses antigen-matching logic to determine if a donor's blood will be accepted or rejected by a patient's immune system.

This project focuses on teaching:
* **List Membership Testing:** Using the `in` and `not in` operators to check for specific antigens.
* **Complex Conditional Logic:** Iterating through a set of donor attributes to find any "illegal" matches for the patient.
* **Data Modeling:** Using a nested dictionary to store biological properties (A, B, and Rh antigens).
* **Boolean Flagging:** Using a "Safe" vs "Unsafe" toggle (`is_safe`) to track the state of a multi-step check.

---

## ✨ Features

* **Authentic Medical Logic:** Follows real-world transfusion rules where the patient must possess all antigens present in the donor's blood.
* **The Universal Donor/Recipient:** Correctly simulates **O-** (empty antigen list) and **AB+** (full antigen list) behavior.
* **Randomized Scenarios:** Generates a new Patient/Donor pair every round to test your knowledge of all 8 major blood types.
* **Detailed Error Feedback:** Explains *why* a transfusion was unsafe (e.g., "the donor has extra antigens").

---

## 🚀 How to Run the Game

### 1. Prerequisites
You need **Python 3** installed.

### 2. Setup and Execution
1.  **Save the Code:** Save the script as `blood_lab.py`.
2.  **Open Terminal:** Navigate to the folder containing the file.
3.  **Run the Script:**
    ```bash
    python blood_lab.py
    ```

### 3. Gameplay Instructions
1.  **Identify the Patient:** Look at the patient's blood type (e.g., **A-**). This means they only recognize the "A" antigen.
2.  **Check the Donor:** Look at the donor's type (e.g., **O-**). Since O- has no antigens, it is safe for anyone.
3.  **Make the Call:** Enter **Y** for Safe or **N** for Unsafe. 
4.  **Watch the Rh Factor:** Remember that a "Positive" (+) type has the Rh antigen, while a "Negative" (-) type does not.



---

## 🧠 Code Structure Highlights

### Antigen Comparison Logic
The core "Engine" of this game is a `for` loop that acts as a security guard. It looks at every antigen the donor has; if the patient is missing even one of them, the transfusion is flagged as unsafe.

```python
# The 'Immune System' Check
for antigen in blood_data[donor]["antigens"]:
    if antigen not in blood_data[patient]["antigens"]:
        is_safe = False # Rejection detected!
        break

