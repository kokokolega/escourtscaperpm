# eCourts Scraperpm

A complete, production-ready Python tool to automatically fetch and display Indian court listing details from the official eCourts website: https://services.ecourts.gov.in/ecourtindia_v6/

## 🎯 Purpose

This tool helps legal professionals and citizens check whether a given court case is listed today or tomorrow, displays its serial number and court name, and optionally downloads the case PDF or the entire cause list.

## 🧱 Features

- Check case listings by CNR number or by Case Type, Case Number, and Year
- Download case PDFs
- Download full cause lists for today or tomorrow
- Clean CLI interface with argparse
- Modern web interface using Python's built-in HTTP server
- Structured JSON output
- Error handling and logging

## 📁 Project Structure

```
ecourt_scraper/
├── ecourt_scraper.py          # Main Python script with CLI
├── requirements.txt           # List of dependencies
├── README.md                 # This file
├── PROJECT_SUMMARY.md        # Project summary
├── example_usage.py          # Example usage demonstrations
├── web_interface.py          # Modern web interface using built-in HTTP server
├── results/
│   ├── case_result.json       # Case search results
│   └── cause_list_today.json  # Today's cause list
└── pdfs/
    └── MHJK01012342022.pdf    # Downloaded case PDFs
```

## ⚙️ Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Usage

### CLI Interface

#### Check today's listing by CNR:
```bash
python ecourt_scraper.py --cnr MHJK01012342022 --today
```

#### Check tomorrow's listing by case type and number:
```bash
python ecourt_scraper.py --type CR --number 1234 --year 2022 --tomorrow
```

#### Download full cause list for today:
```bash
python ecourt_scraper.py --causelist --today
```

#### Download case PDF:
```bash
python ecourt_scraper.py --cnr MHJK01012342022 --today --download-pdf
```

### Web Interface

Start the modern web interface using Python's built-in HTTP server:
```bash
python web_interface.py
```

Then open your browser to `http://localhost:8080` to access the web interface.

The web interface provides:
1. A search form for CNR or case details
2. Results display page with case information
3. PDF download functionality
4. Cause list download options
5. Modern, responsive design with Bootstrap 5
6. Beautiful UI with gradient backgrounds and card-based layout

## 📤 Output Formats

### Console Output
```
[SUCCESS] Case MHJK01012342022 is listed today.
Serial No: 25
Court: Hon. ABC Court
```

### JSON Output (results/case_result.json)
```json
{
  "case_number": "MHJK01012342022",
  "listed_on": "2025-10-16",
  "serial_no": 25,
  "court_name": "Hon. ABC Court",
  "status": "Listed"
}
```

### Cause List (results/cause_list_today.json)
```json
{
  "date": "2025-10-16",
  "cases": [
    {
      "serial_no": 1,
      "case_number": "CR1234/2022",
      "court_name": "Hon. ABC Court",
      "status": "Listed"
    }
  ]
}
```

## 🧰 Technical Details

### Dependencies
- `requests` - For HTTP requests to the eCourts website
- `beautifulsoup4` - For parsing HTML responses
- Python standard libraries: `argparse`, `json`, `os`, `datetime`, `sys`, `logging`, `http.server`

### Functions
- `fetch_case_by_cnr()` - Fetch case details by CNR number
- `fetch_case_by_type_number_year()` - Fetch case details by case type, number, and year
- `check_listing_date()` - Check if a case is listed on a specific date
- `download_pdf()` - Download case PDF
- `download_cause_list()` - Download full cause list
- `save_case_result()` - Save case results to JSON
- `print_case_result()` - Print case results to console

## ⚠️ Disclaimer

This tool is for educational and research purposes only. Users are responsible for ensuring their use complies with the eCourts website's terms of service and all applicable laws. The developers are not responsible for any misuse of this tool.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.