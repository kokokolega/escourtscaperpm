#!/usr/bin/env python3
"""
Example usage of eCourts Scraperpm
"""

import subprocess
import sys

def run_command(command):
    """Run a command and print its output"""
    print(f"Running: {command}\n")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.stdout:
        print("Output:")
        print(result.stdout)
    if result.stderr:
        print("Errors:")
        print(result.stderr)
    print("-" * 50)

def main():
    """Demonstrate various usage examples"""
    print("eCourts Scraperpm - Usage Examples")
    print("=" * 50)
    
    # Example 1: Check today's listing by CNR
    print("Example 1: Check today's listing by CNR")
    run_command("py ecourt_scraper.py --cnr MHJK01012342022 --today")
    
    # Example 2: Check tomorrow's listing by case type and number
    print("Example 2: Check tomorrow's listing by case type and number")
    run_command("py ecourt_scraper.py --type CR --number 1234 --year 2022 --tomorrow")
    
    # Example 3: Download full cause list for today
    print("Example 3: Download full cause list for today")
    run_command("py ecourt_scraper.py --causelist --today")
    
    # Example 4: Check today's listing by CNR and download PDF
    print("Example 4: Check today's listing by CNR and download PDF")
    run_command("py ecourt_scraper.py --cnr MHJK01012342022 --today --download-pdf")
    
    print("All examples completed!")
    print("\nCheck the 'results/' directory for JSON output files.")
    print("Check the 'pdfs/' directory for downloaded PDF files.")

if __name__ == "__main__":
    main()