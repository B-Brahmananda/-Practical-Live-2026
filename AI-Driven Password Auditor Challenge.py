'''
The "AI-Driven" Password Auditor Challenge
Your Requirements:
leaked_db: A list of 5 weak passwords (e.g., "123456", "admin", etc.).
user_passwords: A list of 6 passwords to check.
vulnerable_users: An empty list to store the results.
The Logic:
Loop through each password in user_passwords.
IF the password is in the leaked_db OR the password length is less than 8 characters (the AI/Bonus twist)...
THEN add it to vulnerable_users.
The Output: Print the count and the sorted list.
'''

# 1. Setup your data
leaked_db = ["123456", "password", "qwerty", "admin", "welcome","admin"]
user_passwords = ["123456", "secure_pass_2024", "admin", "tiny", "my_secret_key", "qwerty"]

# 2. Initialize your storage as lists
vulnerable_users = []

# 3. Write your Loop and Logic here -- List
# Hint: Use 'for ... in ...' and 'if ... or len(...) < 8:'
for up in user_passwords:
    if up in leaked_db or len(up)<8:
        vulnerable_users.append(up)
        vulnerable_users.sort()
print(f"list of vulnerable users : ",vulnerable_users)

# 4. Initialize your storage as Sets
vulnerable_users_set = set()

# 5. Write your Loop and Logic here -- Sets
# Hint: Use 'for ... in ...' and 'if ... or len(...) < 8:'
for up in user_passwords:
    if up in leaked_db or len(up)<8:
        vulnerable_users_set.add(up)
        
print(f"set of vulnerable users : ",sorted(vulnerable_users_set))

# 6. Initialize your storage as Dictionary
audit_results = {}
# 7. Write your Loop and Logic here -- Dictionary
# Hint: Use 'for ... in ...' and 'if ... or len(...) < 8:'
for up in user_passwords:
    if up in leaked_db:
        audit_results[up] = "Leaked"
    elif len(up)<5:
        audit_results[up] = "Tiny"

print("--- Security Audit Report ---")          
for pwd, reason in audit_results.items():
    print(f"Dictionary of vulnerable users : ", "password", {pwd}, "reason",{reason})