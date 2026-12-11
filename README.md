# sql-injection-lab
Ssecurity lab exploring SQL Injection vulnerabilities, secure database queries and basic application security using Python, Flask and SQLite.

## About the project

This project started as a practical exercise to understand how SQL Injection works, how vulnerable database queries can be exploited, and how to prevent this type of vulnerability.

The main goal was to investigate the application, understand its query behavior, implement secure solutions and test the results.

- Technologies

- Python 3
- Flask
- SQLite
- SQL
- Linux / Kali Linux / WSL2

 - What I worked on

- Understanding SQL Injection vulnerabilities.
- Analyzing database queries and user input handling.
- Testing application behavior through HTTP requests.
- Replacing unsafe query construction with parameterized queries.
- Validating the corrected implementation.
- Running a basic local performance benchmark.

## Vulnerability & Remediation

One of the main lessons from this lab was understanding the difference between unsafe SQL query construction and parameterized queries.

**Unsafe approach:**
```python
query = "SELECT * FROM users WHERE id = " + user_input
```

**Secure approach:**
```python
query = "SELECT * FROM users WHERE id = ?"
cursor.execute(query, (user_input,))
```

Parameterized queries separate SQL instructions from user-provided data, helping prevent SQL Injection.

 Testing & Validation

The application was tested locally to verify:

- Application behavior with different inputs.
- Database query execution.
- Secure handling of user input.
- Successful compilation and execution after remediation.
- Basic execution-time benchmarking.

## Running locally

Clone the repository:

```bash
git clone https://github.com/emacedolm/sql-injection-lab.git
cd sql-injection-lab
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python3 sqltest.py
```

⚠️ Disclaimer
This project is intended for educational purposes and authorized local testing only.

---

**Author:** Esther Macedo  
**Focus:** Cybersecurity | Web Security | Secure Coding
