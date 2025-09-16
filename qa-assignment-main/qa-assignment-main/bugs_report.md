## BUG-001: SQL Injection Vulnerability in Username Field

**Severity:** Critical  
**Category:** Security

**Description:**
Username field lets you put in SQL injection stuff like quotes and semicolons. I tried some basic SQL attacks and it just accepted everything.

**Steps to Reproduce:**
1. Go to http://localhost:8000/docs
2. Try POST /users with this data:
```json
{
  "username": "test';DROP TABLE users;--",
  "email": "sql_injection@test.com",
  "password": "testpass123",
  "age": 25
}
```
3. User gets created with SQL injection characters in username

**Expected Result:**
Should block dangerous SQL stuff and give validation error

**Actual Result:**
Takes the SQL injection username and creates user normally (201 status)

**Evidence:**
Tried different SQL injection attacks - all worked. No filtering at all.

**Fix Needed:**
Need input validation and proper SQL queries.

---

## BUG-002: XSS Vulnerability in Username Field

**Severity:** High  
**Category:** Security

**Description:**
Username field takes HTML/JavaScript tags without checking. Tried script tags and they got saved.

**Steps to Reproduce:**
1. POST /users with username: `<script>alert('XSS')</script>`
2. Check response

**Expected Result:**
Should block script tags

**Actual Result:**
Makes user with script tags still there (201 status)

**Evidence:**
Script tags get saved in database with no filtering.

**Fix Needed:**
Need HTML cleaning for username.

---

## BUG-003: Pagination Returns Extra Record

**Severity:** Medium  
**Category:** Logic

**Description:**
GET /users with limit=5 gives back 6 users instead of 5. Classic off-by-one bug.

**Steps to Reproduce:**
1. GET /users?limit=5&offset=5
2. Count returned users

**Expected Result:**
Should give back exactly 5 users

**Actual Result:**
Gives back 6 users instead of 5

**Evidence:**
Tried several times - always gives one extra user when using limit.

**Fix Needed:**
Fix the +1 in pagination code.

---

## BUG-004: Stats Endpoint Exposes User Data

**Severity:** Critical  
**Category:** Security

**Description:**
GET /stats?include_details=true shows all user emails and session tokens. Big privacy problem.

**Steps to Reproduce:**
1. GET /stats?include_details=true
2. Check response

**Expected Result:**
Should only show total numbers, no personal stuff

**Actual Result:**
Shows all user emails and session tokens in plain text

**Fix Needed:**
Take out user emails and tokens from stats.

---

## BUG-005: Weak Password Hashing (MD5 + Static Salt)

**Severity:** Critical  
**Category:** Security

**Description:**
Password hashing uses MD5 which is totally broken. Passwords can be cracked super fast.

**Steps to Reproduce:**
1. Check main.py hash_password function
2. See MD5 + static salt usage

**Expected Result:**
Should use bcrypt or something secure for password hashing

**Actual Result:**
Using MD5 with same salt for all passwords

**Evidence:**
Code shows: `hashlib.md5(f"static_salt_2024{password}").hexdigest()`

**Fix Needed:**
Replace with bcrypt and unique salts per password.

---

## BUG-006: Sessions Never Expire

**Severity:** High  
**Category:** Security

**Description:**
Sessions never end

**Steps to Reproduce:**
1. Check verify_session function in main.py
2. See commented out expiry check

**Expected Result:**
Session tokens should expire after some time (like 30 minutes or few hours)

**Actual Result:**
Session tokens never expire, big security risk if someone gets your token.

**Evidence:**
Found `# if datetime.now() > session["expires_at"]:` commented out

**Fix Needed:**
Add token expiration with timeout.

---

## BUG-007: Username Regex Too Permissive

**Severity:** Medium  
**Category:** Validation

**Description:**
Username regex lets you use single letters and weird symbols. Way too loose.

**Steps to Reproduce:**
1. Check username regex in main.py
2. Try usernames like `--` or `..`

**Expected Result:**
Should need at least 3 characters, letters and numbers only

**Actual Result:**
Regex `^[a-zA-Z0-9_.-]+$` allows consecutive special chars

**Evidence:**
Can create users with usernames like `--` or `..` which could cause confusion.

**Fix Needed:**
Make regex more restrictive - require alphanumeric start/end.

---

## BUG-008: Rate Limiting Shared Across All Users

**Severity:** High  
**Category:** Security

**Description:**
All local users share same rate limit because IP detection defaults to 127.0.0.1 for everyone.

**Steps to Reproduce:**
1. Make multiple user creation requests quickly
2. All requests count toward same IP limit

**Expected Result:**
Each user should have individual rate limits

**Actual Result:**
All users share 100 requests/minute limit because they all appear as 127.0.0.1

**Evidence:**
Code shows get_client_ip() returns "127.0.0.1" as fallback for all users.

**Fix Needed:**
Use proper client IP detection or session-based limiting.

---

## BUG-009: Duplicate Email Shows Wrong Error

**Severity:** Medium  
**Category:** Logic

**Description:**
Creating user with existing email gives "Username already exists" error instead of "Email already exists".

**Steps to Reproduce:**
1. Create user with email "test@example.com"
2. Try to create another user with different username but same email
3. Gets wrong error message

**Expected Result:**
Should say "Email already exists"

**Actual Result:**
Says "Username already exists" even though username is different

**Evidence:**
Tested with duplicate emails - always gives wrong error message.

**Fix Needed:**
Check email uniqueness and return correct error message.

---

## BUG-010: No Password Strength Requirements

**Severity:** High  
**Category:** Security

**Description:**
API accepts very weak passwords like "123". No complexity requirements at all.

**Steps to Reproduce:**
1. POST /users with password="123"
2. User gets created successfully

**Expected Result:**
Should reject weak passwords and require minimum strength

**Actual Result:**
Accepts "123" as valid password (201 status)

**Evidence:**
Created user with password="123" - no validation errors.

**Fix Needed:**
Add password complexity rules - minimum length, mixed characters.

---
