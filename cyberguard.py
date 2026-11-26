# Welc Screen
print("========================================")
print("           CYBERGUARD v1.0")
print("     PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

#Info 
username = input("Enter username: ")
email = input("Enter email address: ")
password = input("Enter password (use a SAMPLE password only): ")
age = int(input("Enter age: "))
ip_address = input("Enter IP address: ")
failed_attempts = int(input("Enter number of failed login attempts: "))
status_answer = input("Is the account Active or Inactive? ")

# Convert the Active/Inactive answer into a Boolean
if status_answer.strip().lower() == "active":
    account_active = True
else:
    account_active = False

# Demonstrate data types with type()
print()
print("----------------------------------------")
print("DATA TYPE CHECK")
print("----------------------------------------")
print("username        ->", type(username))
print("email           ->", type(email))
print("password        ->", type(password))
print("age             ->", type(age))
print("ip_address      ->", type(ip_address))
print("failed_attempts ->", type(failed_attempts))
print("account_active  ->", type(account_active))

critical_threshold = 5
threshold_percent = failed_attempts / critical_threshold * 100
print("threshold_percent ->", type(threshold_percent))
print()

#Password Checker
password_length = len(password)

if password_length < 8:
    password_strength = "WEAK"
elif password_length < 12:
    password_strength = "MODERATE"
else:
    password_strength = "STRONG"

# Threat Detection 
# Failed login analysis
if failed_attempts == 0:
    login_message = "No failed login attempts detected."
    login_detail = ""
    threat_level = "LOW"
elif failed_attempts < 5:
    login_message = "[LOW] Low security alert: some failed logins."
    login_detail = ""
    threat_level = "LOW"
else:
    login_message = "[CRITICAL] Multiple failed login attempts!"
    login_detail = "[WARNING] Possible brute-force attack detected."
    threat_level = "HIGH"

# Account status analysis
if account_active == False:
    status_message = "[INFO] Account access is currently disabled."
    account_status_text = "INACTIVE"
else:
    account_status_text = "ACTIVE"
    if failed_attempts < 5:
        status_message = "[OK] No critical login threat detected."
    else:
        status_message = "[ALERT] Active account is under possible attack."


if threat_level == "LOW" and failed_attempts > 0 and password_strength == "WEAK":
    threat_level = "MEDIUM"

if threat_level == "HIGH":
    recommendation_1 = "Investigate the login activity and secure"
    recommendation_2 = "the account immediately."
elif threat_level == "MEDIUM":
    recommendation_1 = "Monitor the account closely and ask the user"
    recommendation_2 = "to choose a stronger password."
else:
    recommendation_1 = "No immediate action required. Continue"
    recommendation_2 = "routine monitoring of the account."

# Report
print("========================================")
print("          CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + account_status_text)
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_strength)
print("Failed Login Attempts: " + str(failed_attempts))
print("Threshold Usage: " + str(round(threshold_percent, 1)) + "% of critical limit")
print()
print("THREAT DETECTION")
print("----------------------------------------")
print(login_message)
if login_detail != "":
    print(login_detail)
print(status_message)
print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print("THREAT LEVEL: " + threat_level)
print()
print("RECOMMENDATION:")
print(recommendation_1)
print(recommendation_2)
print()
print("========================================")
print("          END OF SECURITY REPORT")
print("========================================")
