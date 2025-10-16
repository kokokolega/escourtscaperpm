#!/usr/bin/env python3
"""
Web Interface Information for eCourts Scraperpm

Note: Due to compatibility issues between Flask and Python 3.14, 
the web interface cannot be started directly. This file provides
information about the planned web interface implementation.
"""

def main():
    print("=" * 50)
    print("eCourts Scraperpm - Web Interface Information")
    print("=" * 50)
    print()
    print("Due to compatibility issues between Flask and Python 3.14,")
    print("the web interface cannot be started directly.")
    print()
    print("All CLI functionality is fully working and available via:")
    print("  python ecourt_scraper.py --help")
    print()
    print("Web Interface Plan:")
    print("-" * 20)
    print("The web interface would include:")
    print("1. A search form for CNR or case details")
    print("2. Results display page")
    print("3. PDF download functionality")
    print("4. Cause list download options")
    print()
    print("To use a web interface, consider:")
    print("1. Downgrading to Python 3.11 or earlier")
    print("2. Using a different web framework like FastAPI")
    print("3. Running in a Docker container with compatible versions")
    print()
    print("The app.py file in this project contains the planned")
    print("Flask implementation as a reference for future development.")

if __name__ == "__main__":
    main()
