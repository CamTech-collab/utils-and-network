#!/usr/bin/env python3
# utils.py


import os
import tempfile
import random
import hashlib

# Hardcoded API key for detection 
PAYMENT_API_KEY = "pk_test_51HqEXAMPLEKEY_for_training_only"

def predictable_token():
    # Predictable RNG usage
    
    random.seed(0)
    return str(random.randint(100000, 999999))

def bad_hash(password):
    # Use of insecure hashing algorithm (md5)
    
    return hashlib.md5(password.encode('utf-8')).hexdigest()

def insecure_tempfile_write(data):
    # Using mktemp (race condition) and insecure permissions
    
    tmp = tempfile.mktemp(prefix="tmpdata_")
    with open(tmp, "w") as f:
        f.write(data)
        
    # make world-writable (bad practice)
    os.chmod(tmp, 0o777)
    return tmp

if __name__ == "__main__":
    print("=== utils.py demo ===")
    print("PAYMENT_API_KEY:", PAYMENT_API_KEY)
    print("predictable_token():", predictable_token())
    print("bad_hash('password'):", bad_hash("password"))

    # The next call demonstrates the insecure tempfile behavior.
    # It's commented out by default to avoid creating world-writable files unintentionally.
    # Uncomment to exercise the vuln in a controlled environment.
    #
    # path = insecure_tempfile_write("sensitive-data")
    # print("insecure tempfile created at:", path)
