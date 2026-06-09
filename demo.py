#!/usr/bin/env python3
"""
Demo script to test the Submission & Review System functionality
"""

import os
from main import *

def demo_system():
    """Demonstrate the system with sample data"""
    print("=== DEMO: Day 13 Submission & Review System ===")
    
    # Clean up any existing files for fresh demo
    for file in [REPORTS_FILE, REVIEWS_FILE, IMPROVEMENTS_FILE]:
        if os.path.exists(file):
            os.remove(file)
    
    # Ensure files exist
    ensure_files_exist()
    
    # Demo 1: Submit a sample report
    print("\n1. Submitting a sample report...")
    timestamp = get_timestamp()
    sample_report = f"[REPORT #1] | {timestamp} | Student: Ravi | Scope: testphp.vulnweb.com | Tools: nmap, subfinder | Finding: MySQL 5.0 exposed on port 3306 | Impact: Database could be accessed without authentication\n"
    
    with open(REPORTS_FILE, 'w') as f:
        f.write(sample_report)
    print("✓ Sample report added")
    
    # Demo 2: Add a sample review
    print("\n2. Adding a sample review...")
    sample_review = f"[REVIEW] | {timestamp} | For Report #1 | Reviewer: Priya | Well done: Clear scope defined | Improve: Add CVE reference for MySQL version | Score: 7/10\n"
    
    with open(REVIEWS_FILE, 'w') as f:
        f.write(sample_review)
    print("✓ Sample review added")
    
    # Demo 3: Add sample improvement goals
    print("\n3. Adding sample improvement goals...")
    goals = [
        f"[GOAL #1] | {timestamp} | Research CVE references for identified vulnerabilities",
        f"[GOAL #2] | {timestamp} | Learn more advanced nmap scanning techniques", 
        f"[GOAL #3] | {timestamp} | Practice writing clearer impact summaries"
    ]
    
    with open(IMPROVEMENTS_FILE, 'w') as f:
        for goal in goals:
            f.write(goal + '\n')
    print("✓ Sample improvement goals added")
    
    # Demo 4: Show dashboard
    print("\n4. Class Dashboard:")
    show_class_dashboard()
    
    print("\n=== DEMO COMPLETE ===")
    print("The system is ready to use!")
    print(f"Run: py main.py")
    print("\nFiles created:")
    for file in [REPORTS_FILE, REVIEWS_FILE, IMPROVEMENTS_FILE]:
        if os.path.exists(file):
            print(f"  ✓ {file}")

if __name__ == "__main__":
    demo_system()