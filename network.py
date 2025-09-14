#!/usr/bin/env python3
# network.py

import requests
import subprocess
import os

SERVICE_TOKEN = "svc_tok_ABCDEF123456_insecure_example"

def fetch_url(url):
    # Disables SSL verification (insecure)
    
    resp = requests.get(url, verify=False)  # insecure: SSL verification disabled
    return resp.text

def ping_host(host):
    # Command injection via concatenation of unsanitized user input
    
    cmd = "ping -c 1 " + host
    return subprocess.check_output(cmd, shell=True)

def read_user_file(filename):
    # Path traversal if filename is attacker-controlled
    
    base_dir = "/var/app/data"
    path = os.path.join(base_dir, filename)  # no sanitization
    with open(path, "r") as f:
        return f.read()

if __name__ == "__main__":
    print("=== network.py demo ===")
    print("SERVICE_TOKEN:", SERVICE_TOKEN)

    # NOTE: The following calls are potentially disruptive (network/system/file access).
    # They are commented out by default so you can run this script safely.
    #
    # To exercise them in a controlled environment, uncomment one at a time.
    #
    # print("fetch_url('https://example.com') ->", fetch_url("https://example.com")[:200])
    # print("ping_host('127.0.0.1') ->", ping_host("127.0.0.1"))
    # print("read_user_file('secrets.txt') ->", read_user_file("secrets.txt"))

    print("Demo complete. Uncomment network/system calls in __main__ to exercise vulnerabilities.")
