# NVD CVE Project

This project is a Python-based web application that fetches and displays CVE (Common Vulnerabilities and Exposures) data from the National Vulnerability Database (NVD).

## Features
- Fetches latest CVE data from NVD API
- Stores CVE details in a local SQLite database
- Displays CVE list in a structured format
- Detailed view page for each CVE
- Simple and clean HTML interface

## Technologies Used
- Python
- SQLite
- HTML
- Flask (if used)

## Project Structure
- app.py – Main application file
- fetch_cves.py – Script to fetch CVE data
- db.py – Database connection and operations
- templates/ – HTML templates
- cves.db – SQLite database file

## How to Run
1. Activate virtual environment
2. Install dependencies
3. Run `python app.py`
4. Open browser at `http://localhost:5000`

## Author
Developed as a cybersecurity data project.
