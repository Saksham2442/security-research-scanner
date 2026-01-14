# Automated Web Vulnerability Scanner & Threat Analyzer

A Python-based security research tool that performs automated vulnerability assessment of web applications by detecting OWASP Top 10 security risks such as SQL Injection, Cross-Site Scripting (XSS), insecure security headers, and open network ports.

## Features
- SQL Injection detection  
- XSS detection  
- Security header analysis  
- Open port scanning  
- Risk level classification  
- Automated security report generation with mitigation recommendations  

## Tools & Technologies
- Python 3  
- Nmap  
- Requests, BeautifulSoup  
- OWASP Top 10  

## How to Run
```bash
pip3 install requests beautifulsoup4 python-nmap
brew install nmap
python3 scanner.py
