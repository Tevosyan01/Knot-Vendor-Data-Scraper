# The Knot — Vendor Data Scraper (CSV/TXT input → CSV output)

A Python script that scrapes vendor data from **The Knot** marketplace.  
Given a single URL or a list of URLs (CSV/TXT), it extracts the following fields from each vendor page:

- Company Name  
- Phone  
- Email *(detected via `mailto:` links and fallback text search in HTML)*  
- Website  
- Facebook  
- Instagram  
- Twitter  

---

## Example URL
https://www.theknot.com/marketplace/canoe-club-ballroom-west-bridgewater-ma-263779

---

## Features
- Supports **one URL input** or **file input** (CSV/TXT with multiple URLs).  
- Outputs results into a clean CSV file.  
- Uses **Selenium** with **undetected-chromedriver** for reliable scraping.  
