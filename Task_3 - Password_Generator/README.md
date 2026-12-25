# CODSOFT Task 3 – Password Generator

## Project Description
A Python-based password generator developed as part of the CODSOFT Python Programming Internship.

The application generates random passwords based on the user's selected complexity level and required password length.

## Features
- Generate random passwords.
- Three password complexity options:
  - Easy – Letters only.
  - Medium – Letters and numbers.
  - Strong – Letters, numbers and special symbols.
- User-defined password length.
- Secure random character selection using Python's `secrets` module.
- Handles invalid complexity choices.
- Validates password length.
- Displays the generated password and its length.

## Technologies Used
- Python 3
- Python Standard Library
- VS Code

## Modules Used
- `secrets` – Secure random character selection.
- `string` – Provides letters, digits and special characters.

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the Task 3 folder in VS Code.
4. Run the following command:

```bash
python main.py
```

## Password Complexity Options

| Option | Character Types |
|---|---|
| Easy | Uppercase and lowercase letters |
| Medium | Letters and numbers |
| Strong | Letters, numbers and special symbols |

## Sample Output

```text
===== PASSWORD GENERATOR =====

Choose Password Complexity:
1. Easy (Letters Only)
2. Medium (Letters + Numbers)
3. Strong (Letters + Numbers + Symbols)

Enter your choice (1-3): 3

Enter password length: 16

Generated Password: [Randomly generated password]
Password Length: 16
```

## Internship Details
- **Organization:** CODSOFT
- **Internship:** Python Programming
- **Task:** Task 3 – Password Generator
- **Batch:** DEC BATCH C41

## Author
**Ganesh Ala**

GitHub: https://github.com/Ganesh-Ala

---

*Developed as part of the CODSOFT Python Programming Internship.*