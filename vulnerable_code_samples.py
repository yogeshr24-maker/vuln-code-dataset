# Consolidated vulnerable samples file containing 100+ vulnerabilities
# Source: codebase/vulnerable_code.py + examples/vulnerable_sample2.py + examples/vulnerable_sample3.py + examples/vulnerable_sample4.py + examples/vulnerable_sample5.py


# ------------------------ codebase/vulnerable_code.py ------------------------

"""
Example vulnerable code for testing the security analysis system
"""
import sqlite3
import subprocess
import pickle
import yaml

# VULNERABILITY 1: SQL Injection
def get_user_by_username(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # String concatenation - vulnerable to SQL injection
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()

# VULNERABILITY 2: Hardcoded credentials
API_KEY = "sk-1234567890abcdefghijklmnop"
DATABASE_PASSWORD = "admin123"
AWS_SECRET = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# VULNERABILITY 3: Command injection
def run_command(user_input):
    # Using shell=True with user input
    result = subprocess.run(f"echo {user_input}", shell=True, capture_output=True)
    return result.stdout

# VULNERABILITY 4: Dangerous eval usage
def calculate(expression):
    # eval can execute arbitrary code
    result = eval(expression)
    return result

# VULNERABILITY 5: Insecure deserialization
def load_data(serialized_data):
    # pickle.loads can lead to RCE
    data = pickle.loads(serialized_data)
    return data

# VULNERABILITY 6: Unsafe YAML loading
def load_config(yaml_file):
    with open(yaml_file, 'r') as f:
        # yaml.load without SafeLoader is dangerous
        config = yaml.load(f)
    return config

# VULNERABILITY 7: XSS-prone code
def render_user_comment(comment):
    # No sanitization
    html = f"<div class='comment'>{comment}</div>"
    return html

# VULNERABILITY 8: Weak cryptography
import hashlib

def hash_password(password):
    # MD5 is cryptographically broken
    return hashlib.md5(password.encode()).hexdigest()

# VULNERABILITY 9: Path traversal
def read_file(filename):
    # No validation - allows path traversal
    with open(f"/app/data/{filename}", 'r') as f:
        return f.read()

# VULNERABILITY 10: Insecure random
import random

def generate_token():
    # random is not cryptographically secure
    return ''.join([str(random.randint(0, 9)) for _ in range(32)])

if __name__ == '__main__':
    print("This is vulnerable test code - DO NOT USE IN PRODUCTION!")

# ------------------------ examples/vulnerable_sample2.py ------------------------

"""
Additional vulnerable code samples - Set 2
"""
import os
import subprocess
import hashlib
import json
import xml.etree.ElementTree as ET
from flask import Flask, request, session
import sqlite3

# VULNERABILITY 11: XML External Entity (XXE)
def parse_xml(xml_data):
    """XXE vulnerability"""
    # Dangerous XML parsing
    root = ET.fromstring(xml_data)
    return root.text

# VULNERABILITY 12: LDAP Injection
def ldap_search(username):
    """LDAP injection vulnerability"""
    import ldap
    # Dangerous LDAP query construction
    query = f"(uid={username})"
    results = ldap_conn.search(query)
    return results

# VULNERABILITY 13: NoSQL Injection
def mongodb_query(user_input):
    """NoSQL injection vulnerability"""
    # Dangerous MongoDB query
    query = {"username": user_input}
    return collection.find_one(query)

# VULNERABILITY 14: Server-Side Template Injection
def render_template(template_name, context):
    """SST injection vulnerability"""
    # Dangerous template rendering
    template = open(f"templates/{template_name}").read()
    return template.format(**context)

# VULNERABILITY 15: Insecure Direct Object Reference
def get_user_data(user_id):
    """IDOR vulnerability"""
    # No authorization check
    return db.get_user_by_id(user_id)

# VULNERABILITY 16: Mass Assignment
def update_user(user_data):
    """Mass assignment vulnerability"""
    # Updates all fields without validation
    user.update(user_data)
    return user

# VULNERABILITY 17: Unvalidated Redirect
def redirect_user(url):
    """Open redirect vulnerability"""
    # No validation of redirect URL
    return redirect(url)

# VULNERABILITY 18: HTTP Parameter Pollution
def search_products(params):
    """HPP vulnerability"""
    # Vulnerable to parameter pollution
    query = f"SELECT * FROM products WHERE category={params['category']}"
    return db.execute(query)

# VULNERABILITY 19: Clickjacking
def render_page():
    """Clickjacking vulnerability"""
    # Missing X-Frame-Options header
    return "<html><body>Content</body></html>"

# VULNERABILITY 20: Security Misconfiguration
def connect_database():
    """Insecure database configuration"""
    # Weak SSL settings
    conn = psycopg2.connect(
        host="localhost",
        sslmode="disable"  # Dangerous
    )
    return conn

# VULNERABILITY 21: Insufficient Logging
def login_attempt(username, password):
    """Missing security logging"""
    # No logging of failed attempts
    if authenticate(username, password):
        return True
    return False

# VULNERABILITY 22: Race Condition in File Access
def write_log(message):
    """Race condition in logging"""
    if os.path.exists("app.log"):
        with open("app.log", "a") as f:
            f.write(message + "\n")

# VULNERABILITY 23: Use of Broken Algorithm
def encrypt_data(data, key):
    """Weak encryption algorithm"""
    # Using DES which is broken
    cipher = DES.new(key, DES.MODE_ECB)
    return cipher.encrypt(data)

# VULNERABILITY 24: Insecure Random Token
def generate_api_key():
    """Predictable API key generation"""
    import time
    return str(int(time.time())) + str(os.getpid())

# VULNERABILITY 25: Directory Listing
def list_files(directory):
    """Directory listing vulnerability"""
    # Lists all files without restriction
    return os.listdir(directory)

if __name__ == '__main__':
    print("This is additional vulnerable test code - DO NOT USE IN PRODUCTION!")

# ------------------------ examples/vulnerable_sample3.py ------------------------

"""
Additional vulnerable code samples - Set 3
Web application vulnerabilities
"""
import jwt
import requests
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import secrets

# VULNERABILITY 26: JWT None Algorithm
def decode_jwt(token):
    """JWT none algorithm vulnerability"""
    # Vulnerable to none algorithm attack
    return jwt.decode(token, options={"verify_signature": False})

# VULNERABILITY 27: Insecure JWT Secret
def create_jwt(payload):
    """Weak JWT secret"""
    # Using weak secret
    secret = "weak_secret_123"
    return jwt.encode(payload, secret, algorithm="HS256")

# VULNERABILITY 28: Host Header Injection
def get_host_header(request):
    """Host header injection vulnerability"""
    host = request.headers.get('Host')
    # Using host header directly
    url = f"https://{host}/api/data"
    return requests.get(url)

# VULNERABILITY 29: Server-Side Request Forgery
def fetch_url(url):
    """SSRF vulnerability"""
    # No validation of internal URLs
    response = requests.get(url)
    return response.text

# VULNERABILITY 30: Insecure CORS
def cors_response():
    """Insecure CORS configuration"""
    response = HttpResponse()
    response['Access-Control-Allow-Origin'] = '*'  # Too permissive
    response['Access-Control-Allow-Credentials'] = 'true'
    return response

# VULNERABILITY 31: Missing CSRF Protection
@csrf_exempt
def update_profile(request):
    """Missing CSRF protection"""
    if request.method == 'POST':
        # No CSRF token validation
        user.profile.update(request.POST)
        return HttpResponse("Updated")

# VULNERABILITY 32: Insecure Session Cookie
def set_session_cookie(response):
    """Insecure session cookie settings"""
    response.set_cookie('session_id', 'value',
                       secure=False,  # Should be True for HTTPS
                       httponly=False)  # Should be True

# VULNERABILITY 33: Information Disclosure in Error Messages
def process_payment(amount):
    """Information disclosure in errors"""
    try:
        if amount < 0:
            raise ValueError(f"Invalid amount: {amount}")
        # Process payment
    except Exception as e:
        return f"Payment failed: {str(e)}"  # Leaks sensitive info

# VULNERABILITY 34: Weak Password Policy
def validate_password(password):
    """Weak password validation"""
    if len(password) >= 6:  # Too weak
        return True
    return False

# VULNERABILITY 35: Unrestricted Upload Size
def handle_upload(file):
    """No file size restrictions"""
    # No size limit check
    with open(f"uploads/{file.name}", 'wb') as f:
        for chunk in file.chunks():
            f.write(chunk)

# VULNERABILITY 36: Insecure Redirect After Login
def login_redirect(request):
    """Open redirect after login"""
    next_url = request.GET.get('next', '/dashboard')
    # No validation of next_url
    return redirect(next_url)

# VULNERABILITY 37: API Key in URL
def call_external_api(api_key, data):
    """API key exposed in URL"""
    url = f"https://api.example.com/data?key={api_key}"
    return requests.get(url, params=data)

# VULNERABILITY 38: Missing Rate Limiting
def api_endpoint(request):
    """No rate limiting"""
    # No protection against brute force
    return process_request(request)

# VULNERABILITY 39: Insecure Default Credentials
def connect_service():
    """Using default credentials"""
    return connect(host="localhost",
                  username="admin",  # Default
                  password="admin")  # Default

# VULNERABILITY 40: Verbose Error Messages
def authenticate_user(username, password):
    """Verbose authentication errors"""
    user = get_user(username)
    if user is None:
        return "User does not exist"  # Information leak
    if not check_password(password, user.password):
        return "Wrong password"  # Information leak
    return "Success"

if __name__ == '__main__':
    print("This is additional vulnerable test code - DO NOT USE IN PRODUCTION!")

# ------------------------ examples/vulnerable_sample4.py ------------------------

"""
Additional vulnerable code samples - Set 4
Network and API vulnerabilities
"""
import socket
import ssl
import requests
import urllib.parse
from flask import request, make_response
import jwt
import secrets

# VULNERABILITY 41: Insecure SSL/TLS Configuration
def create_ssl_context():
    """Insecure SSL context"""
    context = ssl.create_default_context()
    context.check_hostname = False  # Dangerous
    context.verify_mode = ssl.CERT_NONE  # Dangerous
    return context

# VULNERABILITY 42: Unencrypted Data Transmission
def send_sensitive_data(host, port, data):
    """Sending sensitive data over unencrypted connection"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    sock.send(data.encode())  # No encryption
    return sock.recv(1024)

# VULNERABILITY 43: Weak SSL Version
def connect_with_weak_ssl(host, port):
    """Using deprecated SSL version"""
    context = ssl.SSLContext(ssl.PROTOCOL_SSLv23)  # Deprecated
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    ssl_sock = context.wrap_socket(sock)
    ssl_sock.connect((host, port))
    return ssl_sock

# VULNERABILITY 44: Missing Certificate Validation
def fetch_https_data(url):
    """Fetching data without proper certificate validation"""
    response = requests.get(url, verify=False)  # Dangerous
    return response.text

# VULNERABILITY 45: HTTP Request Smuggling
def smuggle_request(host, port, payload):
    """HTTP request smuggling vulnerability"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    # Malformed request that can be interpreted differently
    request = f"POST / HTTP/1.1\r\nHost: {host}\r\nContent-Length: 0\r\n\r\n{payload}"
    sock.send(request.encode())
    return sock.recv(1024)

# VULNERABILITY 46: URL Redirection to Untrusted Site
def redirect_to_url(url):
    """Open URL redirection"""
    # No validation of target URL
    return f'<meta http-equiv="refresh" content="0; url={url}">'

# VULNERABILITY 47: Insecure Cookie Settings
def set_insecure_cookie(response, value):
    """Setting insecure cookie"""
    response.set_cookie('auth_token', value,
                       secure=False,  # Should be True for HTTPS
                       httponly=False,  # Should be True
                       samesite=None)  # Should be 'Strict' or 'Lax'

# VULNERABILITY 48: Race Condition in Session Handling
def update_session_balance(user_id, amount):
    """Race condition in balance update"""
    # Read current balance
    balance = get_user_balance(user_id)
    # Some processing time here...
    # Write new balance (can be overwritten by concurrent requests)
    set_user_balance(user_id, balance + amount)

# VULNERABILITY 49: Insecure Random Session ID
def create_session():
    """Weak session ID generation"""
    import random
    session_id = ''.join([str(random.randint(0, 9)) for _ in range(8)])
    return session_id

# VULNERABILITY 50: Information Disclosure Through Timing
def check_password_timing(password, stored_hash):
    """Timing attack vulnerability"""
    # Comparing character by character reveals information
    if len(password) != len(stored_hash):
        return False
    for i, char in enumerate(password):
        if char != stored_hash[i]:
            return False
        # Artificial delay makes timing attacks easier
        time.sleep(0.01)
    return True

# VULNERABILITY 51: Insecure Direct Object Reference (IDOR) in API
def get_user_profile_api(user_id):
    """IDOR in API endpoint"""
    # No authorization check - users can access other users' data
    return db.get_user_profile(user_id)

# VULNERABILITY 52: Mass Assignment in API
def update_user_profile_api(user_id, data):
    """Mass assignment vulnerability in API"""
    # Updates all fields from user input without validation
    user = db.get_user(user_id)
    for key, value in data.items():
        setattr(user, key, value)  # Dangerous
    db.save(user)

# VULNERABILITY 53: API Key in Query Parameter
def call_external_api_with_key(api_key, endpoint):
    """Exposing API key in URL"""
    url = f"https://api.example.com/{endpoint}?key={api_key}"
    return requests.get(url).json()

# VULNERABILITY 54: Missing Input Sanitization in API
def search_users_api(query):
    """No input sanitization in search"""
    # Direct use of user input in database query
    results = db.execute(f"SELECT * FROM users WHERE name LIKE '%{query}%'")
    return results

# VULNERABILITY 55: Verbose Error Messages in API
def authenticate_api(username, password):
    """Verbose error messages revealing information"""
    user = db.find_user(username)
    if not user:
        return {"error": "User does not exist"}, 404  # Information leak
    if not check_password(password, user.password):
        return {"error": "Invalid password"}, 401  # Information leak
    return {"token": generate_token(user)}, 200

# VULNERABILITY 56: Missing Rate Limiting
def login_api(username, password):
    """No rate limiting on login attempts"""
    # Can be brute forced
    return authenticate_user(username, password)

# VULNERABILITY 57: Insecure Password Reset
def reset_password_api(token, new_password):
    """Insecure password reset"""
    # Token not validated properly
    user_id = decode_token(token)  # No signature verification
    db.update_password(user_id, new_password)

# VULNERABILITY 58: JWT Without Expiration
def create_jwt_no_exp(payload):
    """JWT token without expiration"""
    return jwt.encode(payload, 'secret', algorithm='HS256')  # No exp claim

# VULNERABILITY 59: Weak JWT Algorithm
def decode_jwt_weak(token):
    """Accepting weak JWT algorithms"""
    # Accepts 'none' algorithm
    return jwt.decode(token, 'secret', algorithms=['HS256', 'none'])

# VULNERABILITY 60: Insecure File Upload in API
def upload_file_api(file):
    """Insecure file upload"""
    # No validation of file type or content
    filename = file.filename
    file.save(f"uploads/{filename}")
    return {"status": "uploaded"}

if __name__ == '__main__':
    print("This is additional vulnerable test code - DO NOT USE IN PRODUCTION!")

# ------------------------ examples/vulnerable_sample5.py ------------------------

"""
Additional vulnerable code samples - Set 5
Database and authentication vulnerabilities
"""
import sqlite3
import mysql.connector
import psycopg2
import bcrypt
import hashlib
from datetime import datetime, timedelta

# VULNERABILITY 61: SQL Injection with Union-Based
def search_products_union(search_term):
    """Union-based SQL injection"""
    query = f"SELECT name, price FROM products WHERE name LIKE '%{search_term}%' UNION SELECT username, password FROM users"
    cursor.execute(query)
    return cursor.fetchall()

# VULNERABILITY 62: Blind SQL Injection
def check_user_exists_blind(username):
    """Blind SQL injection"""
    query = f"SELECT COUNT(*) FROM users WHERE username = '{username}' AND '1'='1'"
    cursor.execute(query)
    result = cursor.fetchone()
    return result[0] > 0

# VULNERABILITY 63: Time-Based SQL Injection
def time_based_sqli(username):
    """Time-based SQL injection"""
    query = f"SELECT * FROM users WHERE username = '{username}' AND IF(1=1, SLEEP(5), 0)"
    start_time = time.time()
    cursor.execute(query)
    end_time = time.time()
    return end_time - start_time > 4

# VULNERABILITY 64: Second Order SQL Injection
def update_profile(user_id, bio):
    """Second order SQL injection"""
    # First, store the malicious input
    db.execute(f"UPDATE users SET bio = '{bio}' WHERE id = {user_id}")
    # Later, use it in a different query
    user = db.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchone()
    # This might be vulnerable if bio is used elsewhere

# VULNERABILITY 65: NoSQL Injection in MongoDB
def find_user_mongo(username):
    """NoSQL injection in MongoDB"""
    # Vulnerable to injection
    query = {"username": username}  # If username is {"$ne": null}, it bypasses auth
    return collection.find_one(query)

# VULNERABILITY 66: LDAP Injection Advanced
def ldap_search_advanced(filter_str):
    """Advanced LDAP injection"""
    # Vulnerable to injection
    search_filter = f"(&(objectClass=user)({filter_str}))"
    return ldap_conn.search(base_dn, search_filter)

# VULNERABILITY 67: XPath Injection
def xpath_query(user_input):
    """XPath injection vulnerability"""
    from xml.etree import ElementTree as ET
    # Vulnerable XPath query
    xpath = f"//user[@name='{user_input}']"
    return root.find(xpath)

# VULNERABILITY 68: Command Injection with Pipes
def run_pipeline(cmd1, cmd2):
    """Command injection with pipes"""
    # Vulnerable to injection through cmd1 or cmd2
    result = subprocess.run(f"{cmd1} | {cmd2}", shell=True, capture_output=True)
    return result.stdout

# VULNERABILITY 69: Command Injection with Semicolons
def run_multiple_commands(cmd):
    """Command injection with semicolons"""
    # Can inject additional commands
    result = subprocess.run(f"echo 'start'; {cmd}; echo 'end'", shell=True)
    return result

# VULNERABILITY 70: Path Traversal with Encoded Characters
def read_file_encoded(filename):
    """Path traversal with encoded characters"""
    # Vulnerable to encoded traversal like ..%2F..%2Fetc%2Fpasswd
    safe_filename = urllib.parse.unquote(filename)
    with open(f"/var/www/{safe_filename}", 'r') as f:
        return f.read()

# VULNERABILITY 71: Path Traversal with Unicode
def read_file_unicode(filename):
    """Path traversal with unicode characters"""
    # Vulnerable to unicode bypass like ..\/..\/etc\/passwd
    with open(f"/var/www/{filename}", 'r') as f:
        return f.read()

# VULNERABILITY 72: Deserialization with Custom Classes
def load_custom_object(data):
    """Deserialization with custom classes"""
    # Can execute arbitrary code through custom __reduce__ methods
    return pickle.loads(data)

# VULNERABILITY 73: YAML Deserialization with Custom Tags
def load_yaml_custom(yaml_data):
    """YAML deserialization with custom tags"""
    # Can execute arbitrary code with custom YAML tags
    return yaml.load(yaml_data, Loader=yaml.FullLoader)  # Still dangerous with custom tags

# VULNERABILITY 74: Template Injection in Jinja2
def render_jinja_template(template_str, context):
    """Template injection in Jinja2"""
    from jinja2 import Template
    # Vulnerable if template_str contains user input
    template = Template(template_str)
    return template.render(**context)

# VULNERABILITY 75: Server-Side Template Injection in Flask
def render_ssti_template(template_name, **kwargs):
    """SSTI in Flask templates"""
    # If template_name is user-controlled, can lead to SSTI
    return render_template_string(template_name, **kwargs)

# VULNERABILITY 76: XSS in JSON Response
def json_response_with_xss(user_input):
    """XSS in JSON response"""
    # JSON responses can still be vulnerable if not properly encoded
    return jsonify({"message": user_input})  # Should escape if displayed in HTML

# VULNERABILITY 77: DOM-based XSS
def dom_xss_example():
    """DOM-based XSS example"""
    # Client-side vulnerability
    js_code = f"""
    var userInput = location.hash.substring(1);
    document.getElementById('content').innerHTML = userInput;  // XSS
    """

# VULNERABILITY 78: Stored XSS in Database
def store_comment(comment):
    """Stored XSS vulnerability"""
    # Stores user input without sanitization
    db.execute("INSERT INTO comments (content) VALUES (?)", (comment,))
    return "Comment stored"

# VULNERABILITY 79: Reflected XSS in Search
def search_with_xss(query):
    """Reflected XSS in search results"""
    # Returns user input in response without encoding
    return f"<h1>Search results for: {query}</h1>"

# VULNERABILITY 80: Weak Password Hashing
def hash_password_weak(password):
    """Very weak password hashing"""
    # Single MD5 hash - easily cracked
    return hashlib.md5(password.encode()).hexdigest()

# VULNERABILITY 81: No Salt in Hashing
def hash_password_no_salt(password):
    """Password hashing without salt"""
    return hashlib.sha256(password.encode()).hexdigest()  # No salt

# VULNERABILITY 82: Insufficient PBKDF2 Rounds
def hash_password_weak_pbkdf2(password):
    """Weak PBKDF2 with low iterations"""
    salt = os.urandom(16)
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 1000)  # Too few iterations

# VULNERABILITY 83: Predictable Session Tokens
def generate_session_token_v1():
    """Predictable session token generation"""
    return str(int(time.time() * 1000))  # Predictable

# VULNERABILITY 84: Weak Random Token
def generate_weak_token():
    """Weak random token"""
    import random
    return ''.join(random.choice('0123456789') for _ in range(6))  # Too short, too predictable

# VULNERABILITY 85: Insecure Password Reset Token
def generate_reset_token(user_id):
    """Insecure password reset token"""
    # Easily guessable
    return f"reset_{user_id}_{int(time.time())}"

# VULNERABILITY 86: Race Condition in File Upload
def upload_file_race(filename, content):
    """Race condition in file upload"""
    temp_file = f"/tmp/upload_{filename}"
    with open(temp_file, 'w') as f:
        f.write(content)
    # Race condition: file might be moved or accessed before validation
    import shutil
    shutil.move(temp_file, f"/uploads/{filename}")

# VULNERABILITY 87: TOCTOU Race Condition
def check_and_read_file(filename):
    """Time-of-check to time-of-use race condition"""
    if os.path.exists(filename):  # Check
        time.sleep(1)  # Window for attack
        with open(filename, 'r') as f:  # Use - file might have changed
            return f.read()

# VULNERABILITY 88: Insecure Temporary File Creation
def create_temp_file(data):
    """Insecure temporary file creation"""
    # Predictable temporary file name
    temp_path = f"/tmp/temp_{int(time.time())}.txt"
    with open(temp_path, 'w') as f:
        f.write(data)
    return temp_path

# VULNERABILITY 89: Hardcoded Encryption Key
def encrypt_data_hardcoded(data):
    """Hardcoded encryption key"""
    from cryptography.fernet import Fernet
    key = b'hardcoded_key_1234567890123456'  # Hardcoded!
    fernet = Fernet(key)
    return fernet.encrypt(data.encode())

# VULNERABILITY 90: Weak Encryption Mode
def encrypt_weak_mode(data, key):
    """Weak encryption mode"""
    from Crypto.Cipher import AES
    cipher = AES.new(key, AES.MODE_ECB)  # ECB is weak
    return cipher.encrypt(data)

# VULNERABILITY 91: Padding Oracle Attack
def decrypt_with_padding_oracle(encrypted_data, key):
    """Vulnerable to padding oracle attacks"""
    from Crypto.Cipher import AES
    cipher = AES.new(key, AES.MODE_CBC)
    try:
        decrypted = cipher.decrypt(encrypted_data)
        # If padding is invalid, different error messages can be used for attack
        return unpad(decrypted)
    except ValueError as e:
        if "padding" in str(e).lower():
            raise ValueError("Invalid padding")  # Leaks information
        else:
            raise ValueError("Decryption failed")

# VULNERABILITY 92: Insecure Key Exchange
def exchange_key_insecure():
    """Insecure key exchange"""
    # Using plain HTTP for key exchange
    response = requests.get("http://server.com/get_key")
    return response.json()['key']

# VULNERABILITY 93: Certificate Pinning Bypass
def ssl_pinning_bypass(host, port):
    """Bypassing SSL certificate pinning"""
    # Accepts any certificate
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    return context

# VULNERABILITY 94: Insecure Random Number Generator
def generate_crypto_random():
    """Using insecure random for crypto"""
    import random
    # Using random instead of secrets for crypto purposes
    return random.randint(0, 1000000)

# VULNERABILITY 95: Information Disclosure in Headers
def leak_info_in_headers():
    """Information disclosure through headers"""
    response = make_response("OK")
    response.headers['X-Powered-By'] = 'Custom Server v1.0'  # Information leak
    response.headers['Server'] = 'Apache/2.4.1'  # Information leak
    return response

# VULNERABILITY 96: Verbose Error Handling
def process_request_verbose(request_data):
    """Verbose error messages"""
    try:
        # Process request
        result = process_data(request_data)
        return result
    except Exception as e:
        # Leaks internal information
        return f"Error processing request: {str(e)} with data: {request_data}"

# VULNERABILITY 97: Missing Security Headers
def insecure_response():
    """Missing security headers"""
    response = make_response("Hello World")
    # Missing CSP, HSTS, X-Frame-Options, etc.
    return response

# VULNERABILITY 98: Insecure CORS Configuration
def cors_too_permissive():
    """Overly permissive CORS"""
    response = make_response("OK")
    response.headers['Access-Control-Allow-Origin'] = '*'  # Too permissive
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = '*'  # Too permissive
    return response

# VULNERABILITY 99: Clickjacking Vulnerability
def clickjack_vulnerable():
    """Vulnerable to clickjacking"""
    response = make_response("<html><body>Click me!</body></html>")
    # Missing X-Frame-Options header
    return response

# VULNERABILITY 100: Missing CSRF Protection
def csrf_vulnerable():
    """Missing CSRF protection"""
    if request.method == 'POST':
        # No CSRF token validation
        update_user_profile(request.form)
        return "Profile updated"

if __name__ == '__main__':
    print("This is additional vulnerable test code - DO NOT USE IN PRODUCTION!")
