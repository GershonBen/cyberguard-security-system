Personal Security Monitoring System.
CyberGuard is a Python-based command-line security monitoring tool designed to simulate a junior cybersecurity analyst's workflow. It collects basic user account information, evaluates login behavior and password strength, identifies potential security threats (such as brute-force attacks or unauthorized access on disabled accounts), and generates a structured security report.

Table of Contents: 
  1. Features.
  2. How It Works
  3. Prerequisites.
  4. How to Run.
  5. Example Scenarios.
  6. Security Disclaimer

Features:
  1. Analyst Welcome Screen: Displays a clean terminal banner introducing the system and assessment mission.
  2. Account Information Collection: Prompts the user for key account attributes (username, email, password, age, IP address, failed login attempts, and account status) and converts inputs into appropriate Python data types (str, int, float, bool).
  3. Security Threat Detection:
       0 failed attempts: Confirms no failed login activity.
       1–4 failed attempts: Triggers a low-level security alert.
       5 or more failed attempts: Flags a critical warning for a potential brute-force attack.
       Inactive Account Check: Identifies if access is disabled and alerts the analyst.
  4. Password Strength Assessment: Evaluates password length (< 8 characters = Weak, 8–11 characters = Moderate, 12+ characters = Strong) while keeping the actual password hidden from the final report.
  5. Automated Security Report: Compiles all findings, calculates an overall threat level (LOW, MEDIUM, or HIGH), and provides actionable remediation advice.

How It Works:
CyberGuard processes user inputs sequentially using fundamental Python concepts:
  1. Variables & Data Types: Stores text as strings (str), numeric counts and ages as integers (int), risk scores as floats (float), and account state as Booleans (bool).
  2. Conditional Logic (if / elif / else): Evaluates numerical thresholds and Boolean flags to determine threat severity and generate tailored recommendations.
  3. Data Privacy: Ensures sensitive credentials (passwords) are analyzed in memory and never printed in the final report output.

Prerequisites:
  1. Python 3.x installed on your system.
  2. A terminal or command prompt (or any Python IDE such as VS Code or PyCharm).

How to Run:
1. Clone or download the repository:
     bash
   git clone https://github.com/gershonben/cyberguard-security-system.git
cd cyberguard-security-system
2. Run the Python script:
     bash
   python cyberguard.py
3. Follow the on-screen prompts to enter test account details and view the generated security report.

Security Disclaimer:
This project was built for educational purpose to demonstrate foundational Python programming concepts. The password strength check only evaluate character length and does not represent enterprise-grade cryptographic or authentication security. Never enter real passwords or sensitive personal data when testing this concept. 
