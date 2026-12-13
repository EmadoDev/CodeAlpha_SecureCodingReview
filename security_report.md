# Security Code Review Report

## 1. Project Information

| Field | Details |
|---|---|
| Project Name | Student Registration System |
| Internship | CodeAlpha |
| Domain | Cyber Security |
| Task | Task 3 - Secure Coding Review |
| Programming Language | Python |
| Review Method | Manual Code Review and Functional Testing |
| Reviewer | EmadoDev |
| Review Date | December 14, 2026 |

---

## 2. Executive Summary

This security review evaluates a Python-based student
registration application.

The objective is to identify insecure coding practices,
improve input validation, prevent unexpected application
failures, and reduce unnecessary exposure of personal data.

Five findings were identified during the review.
Improvements were implemented and tested in a separate
version of the application.

---

## 3. Scope of Review

The following files were reviewed:

- app.py — Original application
- secure_app.py — Improved application

The review focused on:

- Input validation
- Email format validation
- Age validation
- Exception handling
- Personal data protection

The application is a local educational demonstration
without a database, authentication system or network service.

---

## 4. Review Methodology

The review followed these steps:

1. Examine the original source code.
2. Identify missing security controls.
3. Evaluate potential impacts.
4. Implement recommended improvements.
5. Test the improved application.
6. Document findings and remaining limitations.

---

## 5. Security Findings Summary

| ID | Finding | Risk Level | Status |
|---|---|---|---|
| SEC-01 | Missing Name Validation | Low | Improved |
| SEC-02 | Missing Email Validation | Low | Resolved for syntax |
| SEC-03 | Missing Age Range Validation | Low | Resolved |
| SEC-04 | Improper Exception Handling | Low | Resolved |
| SEC-05 | Personal Data Exposure | Low | Mitigated |

Risk levels reflect the limited impact of this
local educational application.

---

## 6. Detailed Security Findings

### SEC-01 — Missing Name Validation

**Location:** app.py

**Description**

The original application accepts student names
without validating their content or length.

**Original Code**

```python
name = input("Enter student name: ")
```

**Potential Impact**

- Invalid student information
- Poor data quality
- Inconsistent records

**Recommendation**

Validate the name before accepting it.
Apply appropriate length and character restrictions.

**Implemented Improvement**

```python
def validate_name(name):
    name = name.strip()

    return (
        2 <= len(name) <= 50
        and all(
            char.isalpha() or char in " -'"
            for char in name
        )
        and any(char.isalpha() for char in name)
    )
```

**Status:** Improved

---

### SEC-02 — Missing Email Validation

**Location:** app.py

**Description**

The application accepts email addresses without
checking their basic format.

**Original Code**

```python
email = input("Enter email address: ")
```

**Potential Impact**

- Invalid contact information
- Incorrect registration records
- Communication failures

**Recommendation**

Apply email format validation and enforce
an appropriate maximum input length.

**Implemented Improvement**

```python
from email_validator import validate_email as check_email
from email_validator import EmailNotValidError

def validate_email(email):

    try:

        check_email(
            email,
            check_deliverability=False
        )

        return True

    except EmailNotValidError:

        return False
```

**Regression test**

The initial regular expression accepted `sam@example..com`. The revised
validator rejects it and accepts `sam@example.com`. With
`check_deliverability=False`, the application checks syntax only.
Mailbox availability and ownership remain outside the review scope.

**Status:** Resolved for the tested syntax rules

---

### SEC-03 — Missing Age Range Validation

**Location:** app.py

**Description**

The original application converts age into an
integer without checking whether it is within
an acceptable range.

**Original Code**

```python
age = int(age)
```

**Potential Impact**

- Invalid age values
- Inaccurate student records
- Reduced data integrity

**Recommendation**

Ensure that the student's age is within
the application's defined range of 1 to 120.

**Implemented Improvement**

```python
return 1 <= age <= 120
```

**Status:** Resolved for the defined range

---

### SEC-04 — Improper Exception Handling

**Location:** app.py

**Description**

The application terminates unexpectedly when
a non-numeric age is entered.

**Potential Impact**

- Unexpected application termination
- Interrupted registration
- Technical error messages displayed to users

**Recommendation**

Handle invalid conversions using appropriate
exception handling.

**Implemented Improvement**

```python
def validate_age(age):

    try:
        age = int(age)
        return 1 <= age <= 120

    except ValueError:
        return False
```

The improved application allows users to correct
invalid input without restarting the program.

**Status:** Resolved for invalid integer conversion

---

### SEC-05 — Personal Data Exposure

**Location:** app.py

**Description**

The original application displays the complete
email address in the registration summary.

**Original Code**

```python
print("Email:", student["email"])
```

**Potential Impact**

- Unnecessary exposure of personal information
- Privacy risks on shared screens
- Accidental disclosure during demonstrations

**Recommendation**

Mask personal information when displaying
registration summaries.

**Implemented Improvement**

```python
def mask_email(email):

    username, domain = email.rsplit("@", 1)

    return username[0] + "***@" + domain
```

**Example**

Original email:

```text
sam@example.com
```

Masked email:

```text
s***@example.com
```

Masking reduces exposure in the final summary.
The original input remains visible in the terminal.

**Status:** Mitigated

---

## 7. Functional Testing Results

| Test Case | Input | Result | Status |
|---|---|---|---|
| Numeric name | 12345 | Rejected | PASS |
| Valid name | Sam | Accepted | PASS |
| Invalid email | student | Rejected | PASS |
| Valid email | sam@example.com | Accepted | PASS |
| Non-numeric age | abc | Rejected safely | PASS |
| Zero age | 0 | Rejected | PASS |
| Minimum age | 1 | Accepted | PASS |
| Maximum age | 120 | Accepted | PASS |
| Excessive age | 121 | Rejected | PASS |
| Email masking | sam@example.com | `s***@example.com` | PASS |
| Consecutive domain dots | sam@example..com | Rejected | PASS |

---

## 8. Security Improvements

The improved application introduces:

- Input validation
- Character restrictions
- Input length restrictions
- Email syntax validation
- Numeric range validation
- Exception handling
- Email masking
- User-friendly error messages
- Input retry mechanisms

---

## 9. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Application development |
| Visual Studio Code | Source code inspection |
| PowerShell | Program execution and testing |
| email-validator | Email format validation |
| GitHub | Source code management |

---

## 10. Future Recommendations

- Keep the email validation dependency up to date.
- Support a wider range of international names.
- Add automated unit tests.
- Minimize the display of personal information.
- Review validation rules when requirements change.
- Apply appropriate data protection controls if
  persistent storage is introduced.

---

## 11. Conclusion

The security review identified five areas for
improvement in the original application.

The improved version demonstrates better input
validation, error handling and privacy practices.

Functional testing confirmed that the application
handles the tested invalid age inputs without
unexpected termination.

All 11 checks passed. The full address remains visible during input,
and the name rules may exclude some valid names.

This project demonstrates the importance of
integrating security considerations into the
software development process.

---

## Author

EmadoDev

CodeAlpha Cyber Security Internship

Task 3 — Secure Coding Review