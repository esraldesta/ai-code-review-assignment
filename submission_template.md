# AI Code Review Assignment (Python)

## Candidate
- Name: Esral Desta
- Approximate time spent: 1 hour

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- Denominator len(orders) includes cancelled orders (average is too low).
- Division by zero if orders is empty.
- Assumes every order has "amount" and "status" (KeyError if missing).
### Edge cases & risks
- Orders with negative amounts (refunds) were not handled
- Non-numeric amounts could cause a TypeError.
- Infinite or NaN amounts were not filtered, could skew averages.
- Empty order list.

### Code quality / design issues
- Implicit assumptions about input data.
- Business logic not clearly defined (how to treat refunds, negative amounts).
- No documentation or explanation of handling edge cases.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Added filtering for cancelled orders and non-numeric amounts.
- Explicitly separated purchases (>0) and refunds (<0).
- Added handling for NaN or infinite amounts.
- Added metrics: average purchase, average refund, net average.
- Added clear docstring explaining rules.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

- Empty orders list.
- All cancelled orders.
- Orders with missing or non-numeric "amount" or "status".
- Orders with negative amounts (refunds).
- Orders with inf, -inf, or NaN.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- Did not mention missing or non-numeric amounts.
- Did not account for refunds or negative amounts.
- Denominator included cancelled orders.

### Rewritten explanation
- This function calculates three order metrics from a list of orders: average purchase, average refund, and net average. Only orders with numeric amounts that are not cancelled and finite are included. Refunds (negative amounts) are separated, and the net average combines both purchases and refunds. If no valid orders exist, metrics return 0.0.

## 4) Final Judgment
Decision: Approve (new version)
Justification: Robust, handles all edge cases, clearly separates metrics, includes documentation.
Confidence & unknowns: High confidence; behavior is well-defined.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- "@" in email is insufficient (allows invalid emails like "@domain", "user@", "user@@domain.com").

### Edge cases & risks
- Non-string elements in the list.
- Whitespace-only emails.
- Multiple "@" symbols.
- Missing local or domain parts.

### Code quality / design issues
- Misleading function name — “valid” not enforced.
- No docstring.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Check for exactly one "@".
- Verify non-empty local and domain parts.
- Ensure domain contains a dot and doesn’t start/end with a dot.
- Skip non-string elements.
- Add clear docstring.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
Empty list.

- Non-string elements.
- Emails with multiple "@".
- Emails missing local or domain parts.
- Domain edge cases (starts/ends with dot, missing dot).

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Original validation logic did not enforce meaningful validity rules.

### Rewritten explanation
- This function counts emails considered valid by pragmatic rules: must be a string, contain exactly one "@", have non-empty local and domain parts, and a domain containing at least one dot that does not start or end with a dot.

## 4) Final Judgment
- Decision: Approve (new version)
- Justification: Correctly validates emails according to pragmatic rules, handles edge cases, includes docstring.
- Confidence & unknowns: High confidence; not RFC-complete, but sufficient for practical use.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Denominator len(values) includes invalid/None values (incorrect average).
- Division by zero if list is empty or all None.

### Edge cases & risks
- None values.
- Non-numeric strings or objects.
- NaN, +inf, -inf.
- Empty list.

### Code quality / design issues
- No documentation.
- No clear definition of “valid measurement”.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only valid numeric measurements.
- Skip None, non-numeric, NaN, and infinite values.
- Add docstring explaining what constitutes a valid measurement.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

- Empty list or all invalid measurements.
- None, non-numeric strings, NaN, inf, -inf.
- Mixed types (int, float, str).
- Large datasets.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Did not mention filtering NaN or infinite values.
- Denominator calculation was incorrect in original implementation.

### Rewritten explanation
- This function computes the average of all valid numeric measurements. A measurement is valid if it is not None, can be converted to a float, and is finite (not NaN, +inf, or -inf). If no valid measurements exist, it returns 0.0.

## 4) Final Judgment
- Decision: Approve (new version)
- Justification: Correctly handles invalid values, NaN, infinite numbers, empty lists; includes clear docstring.
- Confidence & unknowns: High confidence; complex objects intentionally ignored.
