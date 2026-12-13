# 🔐 Secure Coding Review

A Python-based secure coding review project developed
as part of the CodeAlpha Cyber Security Internship.

## 📌 Project Overview

This project demonstrates how manual source code
review can identify programming weaknesses and
improve application security.

A student registration application was developed,
reviewed and improved using secure coding practices.

## 🎯 Objectives

- Identify insecure coding practices.
- Improve input validation.
- Handle unexpected user input.
- Reduce personal information exposure.
- Document security findings.
- Apply appropriate remediation techniques.

## 🛠️ Technologies Used

- Python
- Email Validator
- Visual Studio Code
- PowerShell
- GitHub

## 📂 Project Structure

| File | Description |
|---|---|
| app.py | Original application |
| secure_app.py | Improved application |
| security_report.md | Security review report |
| requirements.txt | Project dependencies |
| README.md | Project documentation |

## 🔍 Security Findings

| ID | Finding |
|---|---|
| SEC-01 | Missing Name Validation |
| SEC-02 | Missing Email Validation |
| SEC-03 | Missing Age Range Validation |
| SEC-04 | Improper Exception Handling |
| SEC-05 | Personal Data Exposure |

## 🛡️ Security Improvements

- Name validation
- Email syntax validation
- Age range validation
- Exception handling
- Email masking
- Input length restrictions
- Input retry mechanisms

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/EmadoDev/CodeAlpha_SecureCodingReview.git
```

Navigate to the project directory:

```bash
cd CodeAlpha_SecureCodingReview
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## ▶️ Running the Application

Run the original version:

```bash
python app.py
```

Run the improved version:

```bash
python secure_app.py
```

## 📊 Comparison

| Feature | Original | Improved |
|---|---|---|
| Name Validation | No | Yes |
| Email Validation | No | Yes |
| Age Validation | No | Yes |
| Exception Handling | No | Yes |
| Email Masking | No | Yes |
| Input Retry | No | Yes |

## 📄 Security Report

The complete security review is available in:

[Security Review Report](security_report.md)

## ⚠️ Limitations

- Email ownership is not verified.
- Personal information is not permanently stored.
- Email masking applies to the final summary.
- The application is intended for educational use.

## 🎓 Internship Details

- Organization: CodeAlpha
- Domain: Cyber Security
- Task 3: Secure Coding Review

## 👨‍💻 Author

EmadoDev

GitHub: https://github.com/EmadoDev