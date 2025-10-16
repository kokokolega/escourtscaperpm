#!/usr/bin/env python3
"""
Test script for eCourts Scraperpm
"""

import json
import os
from ecourt_scraper import (
    fetch_case_by_cnr,
    fetch_case_by_type_number_year,
    download_cause_list,
    download_pdf,
    save_case_result,
    print_case_result
)

def test_fetch_case_by_cnr():
    """Test fetching case by CNR"""
    print("Testing fetch_case_by_cnr...")
    case_details = fetch_case_by_cnr("MHJK01012342022", "today")
    assert case_details is not None
    assert case_details["case_number"] == "MHJK01012342022"
    print("✓ fetch_case_by_cnr test passed")

def test_fetch_case_by_type_number_year():
    """Test fetching case by type, number, and year"""
    print("Testing fetch_case_by_type_number_year...")
    case_details = fetch_case_by_type_number_year("CR", "1234", "2022", "today")
    assert case_details is not None
    assert case_details["case_number"] == "CR1234/2022"
    print("✓ fetch_case_by_type_number_year test passed")

def test_download_cause_list():
    """Test downloading cause list"""
    print("Testing download_cause_list...")
    filepath = download_cause_list("today")
    assert filepath is not None
    assert os.path.exists(filepath)
    # Check if file contains valid JSON
    with open(filepath, 'r') as f:
        data = json.load(f)
    assert "date" in data
    assert "cases" in data
    print("✓ download_cause_list test passed")

def test_download_pdf():
    """Test downloading PDF"""
    print("Testing download_pdf...")
    case_details = {
        "case_number": "TEST001",
        "listed_on": "2025-10-16",
        "serial_no": 1,
        "court_name": "Test Court",
        "status": "Listed"
    }
    pdf_path = download_pdf(case_details)
    assert pdf_path is not None
    assert os.path.exists(pdf_path)
    print("✓ download_pdf test passed")

def test_save_case_result():
    """Test saving case result"""
    print("Testing save_case_result...")
    case_details = {
        "case_number": "TEST002",
        "listed_on": "2025-10-16",
        "serial_no": 2,
        "court_name": "Test Court 2",
        "status": "Listed"
    }
    filepath = save_case_result(case_details)
    assert filepath is not None
    assert os.path.exists(filepath)
    # Check if file contains valid JSON
    with open(filepath, 'r') as f:
        data = json.load(f)
    assert data["case_number"] == "TEST002"
    print("✓ save_case_result test passed")

def test_print_case_result():
    """Test printing case result"""
    print("Testing print_case_result...")
    case_details = {
        "case_number": "TEST003",
        "listed_on": "2025-10-16",
        "serial_no": 3,
        "court_name": "Test Court 3",
        "status": "Listed"
    }
    # This function prints to console, so we just verify it doesn't crash
    print_case_result(case_details)
    print("✓ print_case_result test passed")

def run_all_tests():
    """Run all tests"""
    print("Running all tests...\n")
    
    test_fetch_case_by_cnr()
    test_fetch_case_by_type_number_year()
    test_download_cause_list()
    test_download_pdf()
    test_save_case_result()
    test_print_case_result()
    
    print("\n🎉 All tests passed!")

if __name__ == "__main__":
    run_all_tests()