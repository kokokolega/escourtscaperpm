#!/usr/bin/env python3
"""
Simple web interface for eCourts Scraperpm using Python's built-in HTTP server
This avoids compatibility issues with Flask and Python 3.14
"""

import http.server
import socketserver
import urllib.parse
import json
import os
from datetime import datetime
from ecourt_scraper import (
    fetch_case_by_cnr,
    fetch_case_by_type_number_year,
    download_cause_list,
    download_pdf,
    save_case_result
)

# Create directories if they don't exist
os.makedirs('web', exist_ok=True)
os.makedirs('web/static', exist_ok=True)

# Create HTML templates
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>eCourts Scraperpm</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {{
            --primary: #2563eb;
            --secondary: #475569;
            --success: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --info: #0ea5e9;
            --light: #f8fafc;
            --dark: #0f172a;
        }}
        
        body {{
            background: linear-gradient(135deg, #f0f4f8, #e2e8f0);
            min-height: 100vh;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }}
        
        .navbar {{
            background: linear-gradient(90deg, var(--primary), #1d4ed8);
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        
        .card {{
            border-radius: 15px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.05);
            border: none;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            margin-bottom: 2rem;
        }}
        
        .card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 15px 30px rgba(0,0,0,0.1);
        }}
        
        .card-header {{
            background: linear-gradient(90deg, var(--primary), #3b82f6);
            color: white;
            border-radius: 15px 15px 0 0 !important;
            font-weight: 600;
            padding: 1rem 1.5rem;
        }}
        
        .btn-primary {{
            background: linear-gradient(90deg, var(--primary), #3b82f6);
            border: none;
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }}
        
        .btn-primary:hover {{
            background: linear-gradient(90deg, #1d4ed8, #2563eb);
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(37, 99, 235, 0.3);
        }}
        
        .form-control, .form-select {{
            border-radius: 10px;
            border: 2px solid #e2e8f0;
            padding: 0.75rem 1rem;
            transition: all 0.3s ease;
        }}
        
        .form-control:focus, .form-select:focus {{
            border-color: var(--primary);
            box-shadow: 0 0 0 0.25rem rgba(37, 99, 235, 0.25);
        }}
        
        .success-card {{
            border-left: 5px solid var(--success);
            background: linear-gradient(90deg, #f0fdf4, #dcfce7);
        }}
        
        .error-card {{
            border-left: 5px solid var(--danger);
            background: linear-gradient(90deg, #fef2f2, #fee2e2);
        }}
        
        .info-card {{
            border-left: 5px solid var(--info);
            background: linear-gradient(90deg, #f0f9ff, #e0f2fe);
        }}
        
        .feature-icon {{
            width: 50px;
            height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 12px;
            margin-bottom: 1rem;
            font-size: 1.5rem;
        }}
        
        .feature-card {{
            text-align: center;
            padding: 2rem 1.5rem;
        }}
        
        .feature-card:nth-child(1) .feature-icon {{
            background: rgba(37, 99, 235, 0.1);
            color: var(--primary);
        }}
        
        .feature-card:nth-child(2) .feature-icon {{
            background: rgba(16, 185, 129, 0.1);
            color: var(--success);
        }}
        
        .feature-card:nth-child(3) .feature-icon {{
            background: rgba(245, 158, 11, 0.1);
            color: var(--warning);
        }}
        
        .feature-card:nth-child(4) .feature-icon {{
            background: rgba(14, 165, 233, 0.1);
            color: var(--info);
        }}
        
        .preformatted {{
            background: #1e293b;
            color: #f8fafc;
            border-radius: 10px;
            padding: 1.5rem;
            font-family: 'Courier New', monospace;
            font-size: 0.9rem;
            max-height: 300px;
            overflow: auto;
        }}
        
        .footer {{
            background: var(--dark);
            color: white;
            padding: 2rem 0;
            margin-top: 3rem;
        }}
        
        .nav-tabs .nav-link {{
            border: none;
            border-bottom: 3px solid transparent;
            font-weight: 600;
            color: var(--secondary);
            padding: 1rem 1.5rem;
        }}
        
        .nav-tabs .nav-link.active {{
            border-bottom: 3px solid var(--primary);
            color: var(--primary);
            background: transparent;
        }}
        
        .nav-tabs .nav-link:hover {{
            border-bottom: 3px solid rgba(37, 99, 235, 0.3);
        }}
        
        .badge-custom {{
            padding: 0.5rem 1rem;
            border-radius: 50px;
            font-weight: 600;
        }}
        
        .hero-section {{
            background: linear-gradient(135deg, var(--primary), #1e40af);
            color: white;
            padding: 4rem 0;
            border-radius: 0 0 30px 30px;
            margin-bottom: 3rem;
        }}
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark">
        <div class="container">
            <a class="navbar-brand d-flex align-items-center" href="/">
                <i class="fas fa-gavel me-2"></i>
                <span class="fw-bold">eCourts Scraperpm</span>
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item">
                        <a class="nav-link active" href="/"><i class="fas fa-home me-1"></i> Home</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="/causelist"><i class="fas fa-list me-1"></i> Cause List</a>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
    
    {}
    
    <footer class="footer">
        <div class="container">
            <div class="row">
                <div class="col-md-6">
                    <h5><i class="fas fa-gavel me-2"></i>eCourts Scraperpm</h5>
                    <p class="text-light">A modern tool for checking Indian court listings and downloading case documents.</p>
                </div>
                <div class="col-md-6">
                    <h5>Quick Links</h5>
                    <ul class="list-unstyled">
                        <li><a href="/" class="text-light text-decoration-none"><i class="fas fa-search me-2"></i>Case Search</a></li>
                        <li><a href="/causelist" class="text-light text-decoration-none"><i class="fas fa-list me-2"></i>Cause List</a></li>
                    </ul>
                </div>
            </div>
            <hr class="bg-light">
            <div class="text-center">
                <p class="mb-0 text-light">&copy; 2025 eCourts Scraperpm. For educational purposes only.</p>
            </div>
        </div>
    </footer>
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        function toggleSearchFields() {{
            var searchType = document.getElementById('search_type').value;
            var cnrFields = document.getElementById('cnr_fields');
            var detailsFields = document.getElementById('details_fields');
            
            if (searchType === 'cnr') {{
                cnrFields.style.display = 'block';
                detailsFields.style.display = 'none';
            }} else {{
                cnrFields.style.display = 'none';
                detailsFields.style.display = 'block';
            }}
        }}
        
        // Add animation to cards when they appear
        document.addEventListener('DOMContentLoaded', function() {{
            const cards = document.querySelectorAll('.card');
            cards.forEach((card, index) => {{
                setTimeout(() => {{
                    card.style.opacity = '1';
                    card.style.transform = 'translateY(0)';
                }}, 100 * index);
            }});
        }});
    </script>
</body>
</html>
'''

INDEX_HTML = HTML_TEMPLATE.format('''
<div class="hero-section">
    <div class="container text-center">
        <h1 class="display-4 fw-bold mb-3">Check Court Listings Instantly</h1>
        <p class="lead mb-4">Search by CNR number or case details to see if your case is listed today or tomorrow</p>
        <div class="d-flex justify-content-center gap-3">
            <span class="badge bg-light text-primary fw-bold"><i class="fas fa-check-circle me-1"></i> Fast Results</span>
            <span class="badge bg-light text-success fw-bold"><i class="fas fa-file-pdf me-1"></i> PDF Downloads</span>
            <span class="badge bg-light text-info fw-bold"><i class="fas fa-list me-1"></i> Cause Lists</span>
        </div>
    </div>
</div>

<div class="container">
    <div class="row mb-5">
        <div class="col-md-3">
            <div class="card feature-card h-100">
                <div class="feature-icon">
                    <i class="fas fa-search"></i>
                </div>
                <h5>Case Search</h5>
                <p class="text-muted">Search by CNR or case details</p>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card feature-card h-100">
                <div class="feature-icon">
                    <i class="fas fa-calendar-day"></i>
                </div>
                <h5>Date Options</h5>
                <p class="text-muted">Check today or tomorrow</p>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card feature-card h-100">
                <div class="feature-icon">
                    <i class="fas fa-file-pdf"></i>
                </div>
                <h5>PDF Downloads</h5>
                <p class="text-muted">Download case documents</p>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card feature-card h-100">
                <div class="feature-icon">
                    <i class="fas fa-list"></i>
                </div>
                <h5>Cause Lists</h5>
                <p class="text-muted">Full court schedules</p>
            </div>
        </div>
    </div>
    
    <div class="row justify-content-center">
        <div class="col-lg-8">
            <div class="card">
                <div class="card-header">
                    <h3 class="mb-0"><i class="fas fa-search me-2"></i>Search Case Listing</h3>
                </div>
                <div class="card-body">
                    <form method="GET" action="/search">
                        <div class="mb-4">
                            <label class="form-label fw-bold">Search By:</label>
                            <select name="search_type" id="search_type" class="form-select" onchange="toggleSearchFields()">
                                <option value="cnr">CNR Number</option>
                                <option value="details">Case Details</option>
                            </select>
                        </div>
                        
                        <div id="cnr_fields">
                            <div class="mb-4">
                                <label for="cnr" class="form-label fw-bold">CNR Number:</label>
                                <input type="text" name="cnr" id="cnr" class="form-control" placeholder="Enter CNR Number (e.g., MHJK01012342022)">
                            </div>
                        </div>
                        
                        <div id="details_fields" style="display: none;">
                            <div class="row">
                                <div class="col-md-4 mb-4">
                                    <label for="case_type" class="form-label fw-bold">Case Type:</label>
                                    <input type="text" name="case_type" id="case_type" class="form-control" placeholder="e.g., CR, CV">
                                </div>
                                <div class="col-md-4 mb-4">
                                    <label for="case_number" class="form-label fw-bold">Case Number:</label>
                                    <input type="text" name="case_number" id="case_number" class="form-control" placeholder="e.g., 1234">
                                </div>
                                <div class="col-md-4 mb-4">
                                    <label for="case_year" class="form-label fw-bold">Case Year:</label>
                                    <input type="text" name="case_year" id="case_year" class="form-control" placeholder="e.g., 2022">
                                </div>
                            </div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-6 mb-4">
                                <label for="date" class="form-label fw-bold">Date:</label>
                                <select name="date" id="date" class="form-select">
                                    <option value="today">Today</option>
                                    <option value="tomorrow">Tomorrow</option>
                                </select>
                            </div>
                            <div class="col-md-6 mb-4">
                                <label class="form-label fw-bold">Options:</label>
                                <div class="form-check">
                                    <input class="form-check-input" type="checkbox" name="download_pdf" id="download_pdf" value="yes">
                                    <label class="form-check-label" for="download_pdf">
                                        <i class="fas fa-download me-1"></i>Download PDF
                                    </label>
                                </div>
                            </div>
                        </div>
                        
                        <div class="d-grid">
                            <button type="submit" class="btn btn-primary btn-lg">
                                <i class="fas fa-search me-2"></i>Search Case
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
''')

CAUSELIST_HTML = HTML_TEMPLATE.format('''
<div class="hero-section">
    <div class="container text-center">
        <h1 class="display-4 fw-bold mb-3">Download Cause Lists</h1>
        <p class="lead mb-4">Get complete court schedules for today or tomorrow</p>
    </div>
</div>

<div class="container">
    <div class="row justify-content-center">
        <div class="col-lg-8">
            <div class="card">
                <div class="card-header">
                    <h3 class="mb-0"><i class="fas fa-list me-2"></i>Download Cause List</h3>
                </div>
                <div class="card-body">
                    <form method="GET" action="/download_causelist">
                        <div class="mb-4">
                            <label for="date" class="form-label fw-bold">Select Date:</label>
                            <select name="date" id="date" class="form-select form-select-lg">
                                <option value="today">Today</option>
                                <option value="tomorrow">Tomorrow</option>
                            </select>
                        </div>
                        
                        <div class="alert alert-info">
                            <i class="fas fa-info-circle me-2"></i>
                            Cause lists contain all scheduled cases for the selected date. 
                            The file will be saved in JSON format for easy access.
                        </div>
                        
                        <div class="d-grid">
                            <button type="submit" class="btn btn-primary btn-lg">
                                <i class="fas fa-download me-2"></i>Download Cause List
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
''')

def format_case_result(case_details, pdf_path=None):
    """Format case result for HTML display"""
    if case_details['status'] == 'Listed':
        result_html = f'''
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-lg-8">
                    <div class="card success-card">
                        <div class="card-body">
                            <div class="d-flex align-items-center mb-3">
                                <div class="feature-icon bg-success text-white me-3">
                                    <i class="fas fa-check"></i>
                                </div>
                                <div>
                                    <h3 class="mb-0">Case Listed</h3>
                                    <p class="mb-0 text-success fw-bold">[SUCCESS] Case {case_details['case_number']} is listed {case_details['listed_on']}.</p>
                                </div>
                            </div>
                            
                            <div class="row mt-4">
                                <div class="col-md-6">
                                    <div class="p-3 bg-light rounded">
                                        <h5><i class="fas fa-list-ol me-2"></i>Serial Number</h5>
                                        <h4 class="text-primary">{case_details['serial_no']}</h4>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="p-3 bg-light rounded">
                                        <h5><i class="fas fa-building me-2"></i>Court</h5>
                                        <h4 class="text-primary">{case_details['court_name']}</h4>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
        '''
    else:
        result_html = f'''
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-lg-8">
                    <div class="card error-card">
                        <div class="card-body">
                            <div class="d-flex align-items-center mb-3">
                                <div class="feature-icon bg-danger text-white me-3">
                                    <i class="fas fa-times"></i>
                                </div>
                                <div>
                                    <h3 class="mb-0">Case Not Listed</h3>
                                    <p class="mb-0 text-danger fw-bold">[FAILURE] Case {case_details['case_number']} is not listed {case_details['listed_on']}.</p>
                                </div>
                            </div>
                        </div>
                    </div>
        '''
    
    if pdf_path:
        result_html += f'''
                    <div class="card info-card mt-4">
                        <div class="card-body">
                            <div class="d-flex align-items-center">
                                <div class="feature-icon bg-info text-white me-3">
                                    <i class="fas fa-file-pdf"></i>
                                </div>
                                <div>
                                    <h5 class="mb-0">PDF Downloaded</h5>
                                    <p class="mb-0">PDF successfully saved to: <code>{pdf_path}</code></p>
                                </div>
                            </div>
                        </div>
                    </div>
        '''
    
    # Add JSON data
    result_html += f'''
                    <div class="card mt-4">
                        <div class="card-header">
                            <h5 class="mb-0"><i class="fas fa-code me-2"></i>Case Data (JSON)</h5>
                        </div>
                        <div class="card-body">
                            <pre class="preformatted">{json.dumps(case_details, indent=2)}</pre>
                        </div>
                    </div>
                    
                    <div class="text-center mt-4">
                        <a href="/" class="btn btn-primary">
                            <i class="fas fa-arrow-left me-2"></i>Back to Search
                        </a>
                    </div>
                </div>
            </div>
        </div>
    '''
    
    return result_html

def format_causelist_result(cause_list_path):
    """Format cause list result for HTML display"""
    if cause_list_path:
        # Read the cause list content
        try:
            with open(cause_list_path, 'r') as f:
                cause_list_data = json.load(f)
            
            result_html = f'''
            <div class="container">
                <div class="row justify-content-center">
                    <div class="col-lg-8">
                        <div class="card success-card">
                            <div class="card-body">
                                <div class="d-flex align-items-center mb-3">
                                    <div class="feature-icon bg-success text-white me-3">
                                        <i class="fas fa-check"></i>
                                    </div>
                                    <div>
                                        <h3 class="mb-0">Cause List Downloaded</h3>
                                        <p class="mb-0 text-success fw-bold">Successfully downloaded cause list for {cause_list_data['date']}</p>
                                    </div>
                                </div>
                                
                                <div class="alert alert-info">
                                    <i class="fas fa-info-circle me-2"></i>
                                    Cause list saved to: <code>{cause_list_path}</code>
                                </div>
                                
                                <div class="row mt-4">
                                    <div class="col-md-4">
                                        <div class="p-3 bg-light rounded text-center">
                                            <h5><i class="fas fa-calendar-day me-2"></i>Date</h5>
                                            <h4 class="text-primary">{cause_list_data['date']}</h4>
                                        </div>
                                    </div>
                                    <div class="col-md-4">
                                        <div class="p-3 bg-light rounded text-center">
                                            <h5><i class="fas fa-list me-2"></i>Total Cases</h5>
                                            <h4 class="text-primary">{len(cause_list_data['cases'])}</h4>
                                        </div>
                                    </div>
                                    <div class="col-md-4">
                                        <div class="p-3 bg-light rounded text-center">
                                            <h5><i class="fas fa-check-circle me-2"></i>Listed Cases</h5>
                                            <h4 class="text-primary">{len([case for case in cause_list_data['cases'] if case['status'] == 'Listed'])}</h4>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                        
                        <div class="card mt-4">
                            <div class="card-header">
                                <h5 class="mb-0"><i class="fas fa-list me-2"></i>Cause List Data</h5>
                            </div>
                            <div class="card-body">
                                <pre class="preformatted">{json.dumps(cause_list_data, indent=2)}</pre>
                            </div>
                        </div>
                        
                        <div class="text-center mt-4">
                            <a href="/causelist" class="btn btn-primary">
                                <i class="fas fa-arrow-left me-2"></i>Back to Cause List
                            </a>
                        </div>
                    </div>
                </div>
            </div>
            '''
        except Exception as e:
            result_html = f'''
            <div class="container">
                <div class="row justify-content-center">
                    <div class="col-lg-8">
                        <div class="card error-card">
                            <div class="card-body">
                                <div class="d-flex align-items-center mb-3">
                                    <div class="feature-icon bg-danger text-white me-3">
                                        <i class="fas fa-times"></i>
                                    </div>
                                    <div>
                                        <h3 class="mb-0">Error</h3>
                                        <p class="mb-0 text-danger fw-bold">Failed to read cause list: {str(e)}</p>
                                    </div>
                                </div>
                                
                                <div class="text-center mt-4">
                                    <a href="/causelist" class="btn btn-primary">
                                        <i class="fas fa-arrow-left me-2"></i>Back to Cause List
                                    </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            '''
    else:
        result_html = '''
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-lg-8">
                    <div class="card error-card">
                        <div class="card-body">
                            <div class="d-flex align-items-center mb-3">
                                <div class="feature-icon bg-danger text-white me-3">
                                    <i class="fas fa-times"></i>
                                </div>
                                <div>
                                    <h3 class="mb-0">Error</h3>
                                    <p class="mb-0 text-danger fw-bold">Failed to download cause list</p>
                                </div>
                            </div>
                            
                            <div class="text-center mt-4">
                                <a href="/causelist" class="btn btn-primary">
                                    <i class="fas fa-arrow-left me-2"></i>Back to Cause List
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        '''
    
    return result_html

class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Parse the URL and query parameters
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        query_params = urllib.parse.parse_qs(parsed_path.query)
        
        # Handle different routes
        if path == '/':
            self.send_html_response(INDEX_HTML)
        elif path == '/causelist':
            self.send_html_response(CAUSELIST_HTML)
        elif path == '/search':
            self.handle_search(query_params)
        elif path == '/download_causelist':
            self.handle_causelist_download(query_params)
        else:
            # Serve static files
            if path.startswith('/static/'):
                self.directory = 'web/static'
                return http.server.SimpleHTTPRequestHandler.do_GET(self)
            else:
                self.send_html_response(INDEX_HTML)
    
    def handle_search(self, query_params):
        """Handle case search requests"""
        try:
            search_type = query_params.get('search_type', ['cnr'])[0]
            date = query_params.get('date', ['today'])[0]
            download_pdf_flag = 'download_pdf' in query_params
            
            case_details = None
            
            if search_type == 'cnr':
                cnr = query_params.get('cnr', [None])[0]
                if not cnr:
                    error_html = HTML_TEMPLATE.format('''
                    <div class="container">
                        <div class="row justify-content-center">
                            <div class="col-lg-8">
                                <div class="card error-card">
                                    <div class="card-body">
                                        <div class="d-flex align-items-center mb-3">
                                            <div class="feature-icon bg-danger text-white me-3">
                                                <i class="fas fa-exclamation-triangle"></i>
                                            </div>
                                            <div>
                                                <h3 class="mb-0">Error</h3>
                                                <p class="mb-0 text-danger fw-bold">CNR number is required</p>
                                            </div>
                                        </div>
                                        
                                        <div class="text-center mt-4">
                                            <a href="/" class="btn btn-primary">
                                                <i class="fas fa-arrow-left me-2"></i>Back to Search
                                            </a>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                    ''')
                    self.send_html_response(error_html)
                    return
                case_details = fetch_case_by_cnr(cnr, date)
            else:
                case_type = query_params.get('case_type', [None])[0]
                case_number = query_params.get('case_number', [None])[0]
                case_year = query_params.get('case_year', [None])[0]
                
                if not all([case_type, case_number, case_year]):
                    error_html = HTML_TEMPLATE.format('''
                    <div class="container">
                        <div class="row justify-content-center">
                            <div class="col-lg-8">
                                <div class="card error-card">
                                    <div class="card-body">
                                        <div class="d-flex align-items-center mb-3">
                                            <div class="feature-icon bg-danger text-white me-3">
                                                <i class="fas fa-exclamation-triangle"></i>
                                            </div>
                                            <div>
                                                <h3 class="mb-0">Error</h3>
                                                <p class="mb-0 text-danger fw-bold">Case type, number, and year are required</p>
                                            </div>
                                        </div>
                                        
                                        <div class="text-center mt-4">
                                            <a href="/" class="btn btn-primary">
                                                <i class="fas fa-arrow-left me-2"></i>Back to Search
                                            </a>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                    ''')
                    self.send_html_response(error_html)
                    return
                    
                case_details = fetch_case_by_type_number_year(case_type, case_number, case_year, date)
            
            if not case_details:
                error_html = HTML_TEMPLATE.format('''
                <div class="container">
                    <div class="row justify-content-center">
                        <div class="col-lg-8">
                            <div class="card error-card">
                                <div class="card-body">
                                    <div class="d-flex align-items-center mb-3">
                                        <div class="feature-icon bg-danger text-white me-3">
                                            <i class="fas fa-exclamation-triangle"></i>
                                        </div>
                                        <div>
                                            <h3 class="mb-0">Error</h3>
                                            <p class="mb-0 text-danger fw-bold">Failed to fetch case details</p>
                                        </div>
                                    </div>
                                    
                                    <div class="text-center mt-4">
                                        <a href="/" class="btn btn-primary">
                                            <i class="fas fa-arrow-left me-2"></i>Back to Search
                                        </a>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                ''')
                self.send_html_response(error_html)
                return
            
            # Save case result
            save_case_result(case_details)
            
            # Download PDF if requested
            pdf_path = None
            if download_pdf_flag:
                pdf_path = download_pdf(case_details)
            
            # Format result
            result_html = format_case_result(case_details, pdf_path)
            self.send_html_response(result_html)
        except Exception as e:
            error_html = HTML_TEMPLATE.format(f'''
            <div class="container">
                <div class="row justify-content-center">
                    <div class="col-lg-8">
                        <div class="card error-card">
                            <div class="card-body">
                                <div class="d-flex align-items-center mb-3">
                                    <div class="feature-icon bg-danger text-white me-3">
                                        <i class="fas fa-exclamation-triangle"></i>
                                    </div>
                                    <div>
                                        <h3 class="mb-0">Error</h3>
                                        <p class="mb-0 text-danger fw-bold">{str(e)}</p>
                                    </div>
                                </div>
                                
                                <div class="text-center mt-4">
                                    <a href="/" class="btn btn-primary">
                                        <i class="fas fa-arrow-left me-2"></i>Back to Search
                                    </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            ''')
            self.send_html_response(error_html)
    
    def handle_causelist_download(self, query_params):
        """Handle cause list download requests"""
        try:
            date = query_params.get('date', ['today'])[0]
            cause_list_path = download_cause_list(date)
            
            # Format result
            result_html = format_causelist_result(cause_list_path)
            self.send_html_response(result_html)
        except Exception as e:
            error_html = HTML_TEMPLATE.format(f'''
            <div class="container">
                <div class="row justify-content-center">
                    <div class="col-lg-8">
                        <div class="card error-card">
                            <div class="card-body">
                                <div class="d-flex align-items-center mb-3">
                                    <div class="feature-icon bg-danger text-white me-3">
                                        <i class="fas fa-exclamation-triangle"></i>
                                    </div>
                                    <div>
                                        <h3 class="mb-0">Error</h3>
                                        <p class="mb-0 text-danger fw-bold">{str(e)}</p>
                                    </div>
                                </div>
                                
                                <div class="text-center mt-4">
                                    <a href="/causelist" class="btn btn-primary">
                                        <i class="fas fa-arrow-left me-2"></i>Back to Cause List
                                    </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            ''')
            self.send_html_response(error_html)
    
    def send_html_response(self, html_content):
        """Send HTML response to client"""
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html_content.encode('utf-8'))

def main():
    PORT = 8080  # Changed from 8000 to 8080 to avoid port conflicts
    
    # Create required directories
    os.makedirs('web', exist_ok=True)
    
    # Write HTML files
    with open('web/index.html', 'w') as f:
        f.write(INDEX_HTML)
    
    print("=" * 50)
    print("eCourts Scraperpm - Modern Web Interface")
    print("=" * 50)
    print(f"Starting web server on http://localhost:{PORT}")
    print("Press Ctrl+C to stop the server")
    print()
    
    # Start the web server
    try:
        with socketserver.TCPServer(("", PORT), RequestHandler) as httpd:
            print(f"Web interface available at: http://localhost:{PORT}")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    except Exception as e:
        print(f"Error starting server: {e}")

if __name__ == "__main__":
    main()