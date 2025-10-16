#!/usr/bin/env python3
"""
Test script to verify that all imports work correctly
"""

try:
    import requests
    print("✓ requests imported successfully")
except ImportError as e:
    print(f"✗ Failed to import requests: {e}")

try:
    from bs4 import BeautifulSoup
    print("✓ BeautifulSoup imported successfully")
except ImportError as e:
    print(f"✗ Failed to import BeautifulSoup: {e}")

try:
    from flask import Flask
    print("✓ Flask imported successfully")
except ImportError as e:
    print(f"✗ Failed to import Flask: {e}")

try:
    import argparse
    print("✓ argparse imported successfully")
except ImportError as e:
    print(f"✗ Failed to import argparse: {e}")

try:
    import json
    print("✓ json imported successfully")
except ImportError as e:
    print(f"✗ Failed to import json: {e}")

try:
    import os
    print("✓ os imported successfully")
except ImportError as e:
    print(f"✗ Failed to import os: {e}")

try:
    from datetime import datetime
    print("✓ datetime imported successfully")
except ImportError as e:
    print(f"✗ Failed to import datetime: {e}")

try:
    import sys
    print("✓ sys imported successfully")
except ImportError as e:
    print(f"✗ Failed to import sys: {e}")

try:
    import logging
    print("✓ logging imported successfully")
except ImportError as e:
    print(f"✗ Failed to import logging: {e}")

print("Import test completed.")