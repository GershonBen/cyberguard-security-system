#Introduction
print("========================================")
print("           CYBERGUARD v1.0")
print("    PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

#User data
username = str(input("Enter username: ")).title()
email = str(input("Enter email address: "))
password = str(input("Enter password: "))
age = int(input("Enter age: "))
ip_address = str(input("Enter IP address: "))
failed_attempts = int(input("Enter failed login attempts: "))
status = str(input("Is the account Active or Inactive? Yes or No: ")).strip().lower()

#Account status
if status == "yes":
    is_active = True
    status_label = "ACTIVE"
else:
    is_active = False
    status_label = "INACTIVE"

#Password check
password_length = len(password)
if password_length < 8:
    password_assessment = "WEAK"
elif password_length <= 11:
    password_assessment = "MODERATE"
else:
    password_assessment = "STRONG"
if is_active == False:
    account_status_msg = "Account access is currently disabled."
    threat_finding_1 = "[WARNING] Account is inactive (access disabled)."
else:
    account_status_msg = "Account is active."
    if failed_attempts < 5:
        threat_finding_1 = "[INFO] Account is active and no critical login threat detected."
    else:
        threat_finding_1 = "[CRITICAL] Active account experiencing high failed login attempts."

#Password atempt and warning
if failed_attempts == 0:
    attempt_status = "No failed login attempts detected."
elif failed_attempts >= 1 and failed_attempts <= 4:
    attempt_status = "Low security alert: Some failed login attempts recorded."
else:
    attempt_status = "Critical warning: Possible brute-force attack."

if failed_attempts >= 5:
    threat_finding_2 = "[CRITICAL] Multiple failed login attempts!\n[WARNING] Possible brute-force attack detected."
elif failed_attempts >= 1:
    threat_finding_2 = "[LOW] Minor failed login activity detected."
else:
    threat_finding_2 = "[NONE] No failed login attempts detected."

if failed_attempts >= 5:
    threat_level = "HIGH"
    recommendation = "Investigate the login activity and secure\nthe account immediately."
elif is_active == False or failed_attempts >= 1 or password_length < 8:
    threat_level = "MEDIUM"
    recommendation = "Review account status, enforce a stronger password,\nand monitor recent login activity."
else:
    threat_level = "LOW"
    recommendation = "No immediate action required. Continue routine\nsecurity monitoring."

#Output
print()
print("========================================")
print("        CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + status_label)
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_assessment)
print("Failed Login Attempts: " + str(failed_attempts))
print("Login Check: " + attempt_status)
print()
print("THREAT DETECTION")
print("----------------------------------------")
print(threat_finding_1)
print(threat_finding_2)
print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print("THREAT LEVEL: " + threat_level)
print()
print("RECOMMENDATION:")
print(recommendation)
print()
print("========================================")
print("         END OF SECURITY REPORT")
print("========================================")