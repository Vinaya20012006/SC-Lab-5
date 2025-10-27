# SC-Lab-5
Static Code Analysis

## Introduction

This project demonstrates the practical application of static analysis tools (**Flake8**, **Pylint**, and **Bandit**) to identify, analyze, and resolve code quality issues in an inventory management system. Through automated code inspection, these tools help improve code security, maintainability, and adherence to coding standards.

## Issues Fixed During Refactoring

The following table summarizes the key issues identified by static analysis tools and the fixes applied:

| Issue Type | Function |line  | Description | Fix Applied |
|------------|----------|-------|-------------|-------------|
| Mutable default argument | `addItem` | 7| `logs=[]` shared across calls | Changed to None default and initialized inside |
| Use of eval() | `main` |56 | eval() can execute malicious input and is a severe security vulnerability. | Removed eval |
| Type validation missing |33 | `addItem` | Invalid types not handled | Added type checks |
| Bare | except: |17-22 | Swallows all errors silently, making debugging difficult and hiding real problems | Use specific exceptions like except KeyError: and log the error |
| Global variable usage | `stock_data` | 5 | Globals reduce maintainability and testability | Use class or pass dict through parameters |


---

## Reflection Questions

### ✅ Question 1: Which issues were the easiest to fix, and which were the hardest? Why?

#### Easiest Fixes:
The most straightforward issues to address were related to **PEP 8 style violations**. These included:
- Replacing old-style `%` formatting with modern f-strings
- Renaming functions from `camelCase` to `snake_case`

These corrections were simple to implement because the static analysis tools provided clear, actionable suggestions for each violation.

Additionally, fixing the **mutable default argument** (`logs=[]`) was relatively straightforward once Pylint flagged it, as this is a well-documented Python pitfall that many developers encounter.

#### Most Challenging Fixes:

The more complex issues that required deeper consideration included:

1. **Implementing proper input validation** — This required ensuring that `item` parameters are strings and `qty` parameters are integers. Successfully implementing this required carefully understanding the existing code logic and modifying the control flow to handle validation properly.

2. **Refactoring exception handling** — Replacing generic `except Exception:` blocks with specific exception handling and proper logging. This involved strategic decisions about how to handle edge cases gracefully without obscuring potential errors.

The most difficult issue was **eliminating the insecure use of `eval()`**. This challenge required evaluating whether this functionality was actually necessary for the program's operation and determining how to safely remove or replace it without disrupting the program's intended behavior.

---

### ✅ Question 2: Did the static analysis tools report any false positives? If so, describe one example.

Overall, there were no true false positives reported by the static analysis tools. However, some warnings from **Pylint** were more focused on stylistic conventions rather than actual program correctness or security concerns. 

For instance, warnings about missing docstrings in smaller utility functions could be considered lower-priority issues in a straightforward script. These warnings were not technically incorrect, but they did not directly impact the program's functionality, security, or immediate maintainability.

---

### ✅ Question 3: How would you integrate static analysis tools into your actual software development workflow?

To effectively incorporate static analysis tools into the development process, I would implement them at several key stages:

1. **Local Development Environment:** Before creating a commit, developers would run `flake8`, `pylint`, and `bandit` locally to catch and resolve issues early in the development cycle.

2. **Pre-commit Hooks:** Set up automated checks using tools like `pre-commit` to enforce style guidelines and security standards before any code changes can be committed to the repository.

3. **CI/CD Pipeline Integration:** Integrate these static analysis tools into continuous integration pipelines (such as GitHub Actions or GitLab CI) to ensure that pull requests cannot be merged unless all static checks pass.

4. **Automated Reporting:** Generate detailed HTML or text reports for code reviews, allowing development teams to track code quality metrics and trends over time.

This multi-layered approach ensures that code maintains high standards of security, readability, and maintainability throughout its entire lifecycle.

---

### ✅ Question 4: What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

After implementing the fixes recommended by the static analysis tools, several significant improvements were observed:

✅ **Enhanced Security** — Removal of insecure `eval()` usage eliminated potential injection vulnerabilities
✅ **Improved Predictability** — Fixing mutable default arguments eliminated unexpected behavior
✅ **Greater Robustness** — Type validation prevents invalid inputs from causing runtime errors
✅ **Better Debuggability** — Proper logging implementation improved traceability and troubleshooting capabilities
✅ **Increased Readability** — Modern f-string formatting and consistent naming conventions make the code more approachable
✅ **Enhanced Maintainability** — PEP 8 compliance ensures the code follows established standards, making it easier for other developers to read, understand, and modify

In summary, the codebase evolved from a potentially problematic prototype to a well-structured, maintainable, and production-ready application.

---

## Summary & Key Takeaways

This exercise successfully demonstrated the practical application and effectiveness of static analysis tools in identifying and resolving code quality issues within a Python project. Through automated analysis, these tools provided valuable insights that might not be immediately apparent during manual code reviews, including:

- Potential runtime bugs and logical errors
- Security vulnerabilities and risks
- Style inconsistencies and PEP 8 violations
- Opportunities for improved maintainability

### Static Analysis Tools Utilized:
- **Flake8** — Style guide enforcement and PEP 8 compliance checking
- **Pylint** — Comprehensive code quality analysis and error detection
- **Bandit** — Security vulnerability scanning and risk assessment

### Project Files:
- 📄 `inventory_system.py` - Original codebase containing identified issues
- 📄 `inventory_system_cleaned.py` - Refactored version after applying recommended fixes
- 📄 `inventory.json` - Sample inventory data file
- 📄 `flake8_report.txt` - Flake8 analysis output
- 📄 `pylint_report.txt` - Pylint analysis output
- 📄 `bandit_report.txt` - Bandit security scan results
- 📄 `pylint_report_updated.txt` - Pylint analysis output(updated)
- 📄 `bandit_report_updated.txt` - Bandit security scan results(updated)


