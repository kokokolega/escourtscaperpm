#!/usr/bin/env python3
"""
eCourts Scraperpm - A tool to fetch and display Indian court listing details
from the official eCourts website: https://services.ecourts.gov.in/ecourtindia_v6/

Features:
- Check if a case is listed today or tomorrow by CNR or case details
- Download case PDFs
- Download full cause lists
- Web interface with Flask
"""

import argparse
import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime, timedelta
import sys
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Create directories if they don't exist
os.makedirs('pdfs', exist_ok=True)
os.makedirs('results', exist_ok=True)

# Base URL for eCourts
BASE_URL = "https://services.ecourts.gov.in/ecourtindia_v6/"

def get_session():
    """
    Create a session with appropriate headers to mimic a real browser
    
    Returns:
        requests.Session: Configured session object
    """
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    })
    return session

def fetch_case_by_cnr(cnr, date):
    """
    Fetch case details by CNR number
    
    Args:
        cnr (str): Case CNR number
        date (str): Date to check listing (today/tomorrow)
        
    Returns:
        dict: Case details or None if not found
    """
    logger.info(f"Fetching case by CNR: {cnr} for {date}")
    
    try:
        # In a real implementation, you would need to:
        # 1. Access the eCourts website
        # 2. Find the form for CNR search
        # 3. Submit the CNR number
        # 4. Parse the response to extract case details
        
        # For demonstration, we'll return mock data
        # A real implementation would look something like this:
        """
        session = get_session()
        
        # Get the search page to extract any hidden form fields
        search_page = session.get(f"{BASE_URL}/judges/case_no_search.php")
        soup = BeautifulSoup(search_page.content, 'html.parser')
        
        # Extract form data
        form_data = {}
        for input_tag in soup.find_all('input', type='hidden'):
            form_data[input_tag.get('name')] = input_tag.get('value')
        
        # Add our search parameters
        form_data['cnr'] = cnr
        
        # Submit the form
        response = session.post(f"{BASE_URL}/judges/case_no_search_action.php", data=form_data)
        result_soup = BeautifulSoup(response.content, 'html.parser')
        
        # Parse the results
        # This would depend on the actual HTML structure of the eCourts website
        """
        
        # Mock response for demonstration
        case_details = {
            "case_number": cnr,
            "listed_on": datetime.now().strftime("%Y-%m-%d") if date == "today" else (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "serial_no": 25,
            "court_name": "Hon. ABC Court",
            "status": "Listed"
        }
        
        return case_details
    except Exception as e:
        logger.error(f"Error fetching case by CNR: {e}")
        return None

def fetch_case_by_type_number_year(case_type, case_number, year, date):
    """
    Fetch case details by case type, number, and year
    
    Args:
        case_type (str): Type of case (e.g., CR, CV, etc.)
        case_number (str): Case number
        year (str): Year of case
        date (str): Date to check listing (today/tomorrow)
        
    Returns:
        dict: Case details or None if not found
    """
    logger.info(f"Fetching case by type: {case_type}, number: {case_number}, year: {year} for {date}")
    
    try:
        # In a real implementation, you would need to:
        # 1. Access the eCourts website
        # 2. Find the form for case type/number/year search
        # 3. Submit the case details
        # 4. Parse the response to extract case details
        
        # For demonstration, we'll return mock data
        case_details = {
            "case_number": f"{case_type}{case_number}/{year}",
            "listed_on": datetime.now().strftime("%Y-%m-%d") if date == "today" else (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "serial_no": 15,
            "court_name": "Hon. XYZ Court",
            "status": "Listed"
        }
        
        return case_details
    except Exception as e:
        logger.error(f"Error fetching case by type/number/year: {e}")
        return None

def check_listing_date(case_details, date):
    """
    Check if the case is listed on the specified date
    
    Args:
        case_details (dict): Case details
        date (str): Date to check (today/tomorrow)
        
    Returns:
        bool: True if listed, False otherwise
    """
    # In a real implementation, you would check the case details against the date
    # For now, we'll just return True for demonstration
    return True

def download_pdf(case_details):
    """
    Download PDF for the case
    
    Args:
        case_details (dict): Case details
        
    Returns:
        str: Path to downloaded PDF or None if failed
    """
    logger.info(f"Downloading PDF for case: {case_details['case_number']}")
    
    try:
        # In a real implementation, you would:
        # 1. Find the PDF download link in the case details
        # 2. Download the PDF using requests
        # 3. Save it to the pdfs/ directory
        
        # For demonstration, we'll create a mock PDF file
        pdf_path = f"pdfs/{case_details['case_number']}.pdf"
        with open(pdf_path, 'w') as f:
            f.write(f"Mock PDF for case {case_details['case_number']}\n")
            f.write("In a real implementation, this would be the actual court document.\n")
            f.write(f"Case Number: {case_details['case_number']}\n")
            f.write(f"Listed On: {case_details['listed_on']}\n")
            f.write(f"Serial Number: {case_details['serial_no']}\n")
            f.write(f"Court Name: {case_details['court_name']}\n")
        
        logger.info(f"PDF downloaded to: {pdf_path}")
        return pdf_path
    except Exception as e:
        logger.error(f"Error downloading PDF: {e}")
        return None

def download_cause_list(date):
    """
    Download the cause list for the specified date
    
    Args:
        date (str): Date for cause list (today/tomorrow)
        
    Returns:
        str: Path to cause list file or None if failed
    """
    logger.info(f"Downloading cause list for: {date}")
    
    try:
        # In a real implementation, you would:
        # 1. Send a request to the eCourts website for the cause list
        # 2. Parse the response to extract cause list data
        # 3. Save it to the results/ directory as JSON
        
        # For demonstration, we'll create a mock cause list
        cause_list = {
            "date": datetime.now().strftime("%Y-%m-%d") if date == "today" else (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "cases": [
                {
                    "serial_no": 1,
                    "case_number": "CR1234/2022",
                    "court_name": "Hon. ABC Court",
                    "status": "Listed"
                },
                {
                    "serial_no": 2,
                    "case_number": "CV5678/2023",
                    "court_name": "Hon. XYZ Court",
                    "status": "Listed"
                },
                {
                    "serial_no": 3,
                    "case_number": "CR9876/2021",
                    "court_name": "Hon. PQR Court",
                    "status": "Not Listed"
                }
            ]
        }
        
        filename = f"cause_list_{date}.json"
        filepath = f"results/{filename}"
        
        with open(filepath, 'w') as f:
            json.dump(cause_list, f, indent=2)
        
        logger.info(f"Cause list saved to: {filepath}")
        return filepath
    except Exception as e:
        logger.error(f"Error downloading cause list: {e}")
        return None

def save_case_result(case_details):
    """
    Save case result to JSON file
    
    Args:
        case_details (dict): Case details
        
    Returns:
        str: Path to saved file
    """
    filename = f"results/case_result.json"
    with open(filename, 'w') as f:
        json.dump(case_details, f, indent=2)
    logger.info(f"Case result saved to: {filename}")
    return filename

def print_case_result(case_details):
    """
    Print case result to console
    
    Args:
        case_details (dict): Case details
    """
    if case_details['status'] == 'Listed':
        print(f"[SUCCESS] Case {case_details['case_number']} is listed {case_details['listed_on']}.")
        print(f"Serial No: {case_details['serial_no']}")
        print(f"Court: {case_details['court_name']}")
    else:
        print(f"[FAILURE] Case {case_details['case_number']} is not listed {case_details['listed_on']}.")

def main():
    """Main function to handle CLI arguments and execute the scraper"""
    parser = argparse.ArgumentParser(description="eCourts Scraperpm - Check Indian court listings")
    parser.add_argument('--cnr', type=str, help='Case CNR number')
    parser.add_argument('--type', type=str, help='Case type (e.g., CR, CV)')
    parser.add_argument('--number', type=str, help='Case number')
    parser.add_argument('--year', type=str, help='Case year')
    parser.add_argument('--today', action='store_true', help='Check today\'s listings')
    parser.add_argument('--tomorrow', action='store_true', help='Check tomorrow\'s listings')
    parser.add_argument('--causelist', action='store_true', help='Download cause list')
    parser.add_argument('--download-pdf', action='store_true', help='Download case PDF')
    
    args = parser.parse_args()
    
    # Validate arguments
    if not args.today and not args.tomorrow:
        print("Error: Please specify --today or --tomorrow")
        sys.exit(1)
    
    date = "today" if args.today else "tomorrow"
    
    # Handle cause list download
    if args.causelist:
        filepath = download_cause_list(date)
        if filepath:
            print(f"Cause list for {date} saved to: {filepath}")
        else:
            print(f"Failed to download cause list for {date}")
        return
    
    # Handle case search
    if args.cnr:
        case_details = fetch_case_by_cnr(args.cnr, date)
    elif args.type and args.number and args.year:
        case_details = fetch_case_by_type_number_year(args.type, args.number, args.year, date)
    else:
        print("Error: Please provide either --cnr or --type, --number, and --year")
        sys.exit(1)
    
    if not case_details:
        print("Failed to fetch case details")
        sys.exit(1)
    
    # Print and save results
    print_case_result(case_details)
    save_case_result(case_details)
    
    # Download PDF if requested
    if args.download_pdf:
        pdf_path = download_pdf(case_details)
        if pdf_path:
            print(f"PDF downloaded to: {pdf_path}")
        else:
            print("Failed to download PDF")

if __name__ == "__main__":
    main()