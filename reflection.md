# Reflection — Static Code Analysis Lab

### 1. What issues were detected by the static analysis tools?
When I first ran Bandit, Flake8, and Pylint on my code, they detected multiple issues. Bandit flagged security problems like the use of `eval()` and a bare `try/except` block that could hide real errors. Flake8 showed formatting issues such as long lines and missing blank lines between functions. Pylint identified naming convention problems (non-snake_case function names), mutable default arguments, and missing docstrings. Together, these tools highlighted both security vulnerabilities and coding standard violations that I had previously overlooked.

---

### 2. How did you fix those issues?
I fixed each issue systematically. I removed the `eval()` statement and rewrote the logic safely. The bare `try/except` was replaced with explicit error handling using conditional checks and logging. I renamed all functions and variables to follow the Python `snake_case` naming convention and broke long lines to meet the 79-character limit. For mutable defaults, I replaced list defaults like `[]` with `None` and initialized them properly inside functions. I also used `with open(..., encoding='utf-8')` to handle files safely and avoid resource leaks. Finally, I disabled unnecessary docstring warnings while keeping the code clean and unique.

---

### 3. What did you learn from this process?
This lab taught me that static analysis tools are not just for checking style — they actively help catch hidden bugs, security risks, and bad practices early in development. I learned how each tool focuses on a different aspect: Bandit helps secure the code, Flake8 enforces readability and formatting, and Pylint checks for logic, naming, and best practices. I also learned how small fixes, like naming or indentation, make a big difference in readability and maintainability. Overall, I became more aware of writing code that is not just functional but also clean, safe, and professional.

---

### 4. What changes did you notice in your code after applying the fixes?
After applying all the fixes, the difference between the old and new code was very clear. The final version is more structured, secure, and readable. Bandit showed no security issues, Flake8 had zero warnings, and Pylint gave a perfect 10/10 score. The code now follows proper conventions, handles errors safely, and runs without any warnings. More importantly, I now feel confident that my code meets professional standards and can be maintained easily by others. This lab made me appreciate the importance of continuous code review and automated analysis tools in real-world development.
