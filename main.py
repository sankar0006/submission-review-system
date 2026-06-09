#!/usr/bin/env python3
"""
Day 13: Submission & Review System
A simple Python terminal application for managing student report submissions,
peer reviews, and improvement goals during Cybersecurity Training Program.

No web server. No database. No external libraries.
Just Python + plain text files.
"""

import os
from datetime import datetime

# File paths for data storage
REPORTS_FILE = "reports.txt"
REVIEWS_FILE = "reviews.txt"
IMPROVEMENTS_FILE = "improvements.txt"

def ensure_files_exist():
    """Create data files if they don't exist"""
    for file in [REPORTS_FILE, REVIEWS_FILE, IMPROVEMENTS_FILE]:
        if not os.path.exists(file):
            with open(file, 'w') as f:
                pass  # Create empty file

def get_timestamp():
    """Get current timestamp in readable format"""
    return datetime.now().strftime("%Y-%m-%d %H:%M")

def get_report_count():
    """Get the number of reports for auto-numbering"""
    if not os.path.exists(REPORTS_FILE):
        return 0
    
    with open(REPORTS_FILE, 'r') as f:
        lines = f.readlines()
    
    return len([line for line in lines if line.strip()])

def submit_report():
    """F1 - Submit Report"""
    print("\n=== SUBMIT REPORT ===")
    
    # Get report number
    report_num = get_report_count() + 1
    
    # Collect required information
    name = input("Your name: ").strip()
    if not name:
        print("Name is required!")
        return
    
    scope = input("Target scope (e.g., testphp.vulnweb.com): ").strip()
    if not scope:
        print("Target scope is required!")
        return
    
    tools = input("Tools used (e.g., nmap, subfinder): ").strip()
    if not tools:
        print("Tools used is required!")
        return
    
    finding = input("Key finding: ").strip()
    if not finding:
        print("Key finding is required!")
        return
    
    impact = input("Impact summary: ").strip()
    if not impact:
        print("Impact summary is required!")
        return
    
    # Create report entry
    timestamp = get_timestamp()
    entry = f"[REPORT #{report_num}] | {timestamp} | Student: {name} | Scope: {scope} | Tools: {tools} | Finding: {finding} | Impact: {impact}\n"
    
    # Save to file
    with open(REPORTS_FILE, 'a') as f:
        f.write(entry)
    
    print(f"\n✓ Report #{report_num} submitted successfully!")
    input("Press Enter to continue...")

def view_all_reports():
    """F2 - View All Reports"""
    print("\n=== ALL REPORTS ===")
    
    if not os.path.exists(REPORTS_FILE):
        print("No reports found.")
        input("Press Enter to continue...")
        return
    
    with open(REPORTS_FILE, 'r') as f:
        lines = f.readlines()
    
    if not lines:
        print("No reports found.")
        input("Press Enter to continue...")
        return
    
    for line in lines:
        if line.strip():
            parts = line.strip().split(" | ")
            if len(parts) >= 6:
                print(f"\n{parts[0]}")  # Report number and timestamp
                print(f"Timestamp: {parts[1]}")
                print(f"{parts[2]}")    # Student name
                print(f"{parts[3]}")    # Scope
                print(f"{parts[4]}")    # Tools
                print(f"Finding: {parts[5]}")
                if len(parts) > 6:
                    print(f"Impact: {parts[6]}")
                print("-" * 50)
    
    input("Press Enter to continue...")

def add_peer_review():
    """F3 - Add Peer Review"""
    print("\n=== ADD PEER REVIEW ===")
    
    # Show available reports first
    if not os.path.exists(REPORTS_FILE):
        print("No reports available to review.")
        input("Press Enter to continue...")
        return
    
    with open(REPORTS_FILE, 'r') as f:
        report_lines = f.readlines()
    
    if not report_lines:
        print("No reports available to review.")
        input("Press Enter to continue...")
        return
    
    print("Available reports:")
    for i, line in enumerate(report_lines, 1):
        if line.strip():
            parts = line.strip().split(" | ")
            if len(parts) >= 3:
                print(f"{i}. {parts[0]} by {parts[2]}")
    
    # Get report selection
    try:
        choice = int(input(f"\nSelect report number (1-{len(report_lines)}): "))
        if choice < 1 or choice > len(report_lines):
            print("Invalid selection!")
            input("Press Enter to continue...")
            return
    except ValueError:
        print("Invalid input! Please enter a number.")
        input("Press Enter to continue...")
        return
    
    # Get reviewer information
    reviewer = input("Your name (reviewer): ").strip()
    if not reviewer:
        print("Reviewer name is required!")
        return
    
    well_done = input("What was done well: ").strip()
    if not well_done:
        print("Feedback on what was done well is required!")
        return
    
    improve = input("What needs improvement: ").strip()
    if not improve:
        print("Improvement feedback is required!")
        return
    
    try:
        score = int(input("Score (1-10): "))
        if score < 1 or score > 10:
            print("Score must be between 1 and 10!")
            return
    except ValueError:
        print("Invalid score! Please enter a number between 1-10.")
        return
    
    # Create review entry
    timestamp = get_timestamp()
    entry = f"[REVIEW] | {timestamp} | For Report #{choice} | Reviewer: {reviewer} | Well done: {well_done} | Improve: {improve} | Score: {score}/10\n"
    
    # Save to file
    with open(REVIEWS_FILE, 'a') as f:
        f.write(entry)
    
    print(f"\n✓ Review for Report #{choice} submitted successfully!")
    input("Press Enter to continue...")

def view_all_reviews():
    """F4 - View All Reviews"""
    print("\n=== ALL REVIEWS ===")
    
    if not os.path.exists(REVIEWS_FILE):
        print("No reviews found.")
        input("Press Enter to continue...")
        return
    
    with open(REVIEWS_FILE, 'r') as f:
        lines = f.readlines()
    
    if not lines:
        print("No reviews found.")
        input("Press Enter to continue...")
        return
    
    for line in lines:
        if line.strip():
            parts = line.strip().split(" | ")
            if len(parts) >= 6:
                print(f"\n{parts[0]}")  # Review header
                print(f"Timestamp: {parts[1]}")
                print(f"{parts[2]}")    # For Report #X
                print(f"{parts[3]}")    # Reviewer name
                print(f"{parts[4]}")    # Well done
                print(f"{parts[5]}")    # Improve
                if len(parts) > 6:
                    print(f"{parts[6]}")    # Score
                print("-" * 50)
    
    input("Press Enter to continue...")

def add_improvement_goal():
    """F5 - Add Improvement Goal"""
    print("\n=== ADD IMPROVEMENT GOAL ===")
    
    # Get current goal count
    goal_count = 0
    if os.path.exists(IMPROVEMENTS_FILE):
        with open(IMPROVEMENTS_FILE, 'r') as f:
            lines = f.readlines()
        goal_count = len([line for line in lines if line.strip()])
    
    print(f"Current improvement goals: {goal_count}")
    print("Homework target: 3-5 goals")
    
    goal = input("\nEnter your improvement goal based on mentor feedback: ").strip()
    if not goal:
        print("Improvement goal cannot be empty!")
        return
    
    # Create goal entry
    timestamp = get_timestamp()
    goal_num = goal_count + 1
    entry = f"[GOAL #{goal_num}] | {timestamp} | {goal}\n"
    
    # Save to file
    with open(IMPROVEMENTS_FILE, 'a') as f:
        f.write(entry)
    
    new_count = goal_count + 1
    print(f"\n✓ Improvement goal #{goal_num} added successfully!")
    
    # Show progress toward homework target
    if new_count < 3:
        print(f"Progress: {new_count}/3 goals (need {3 - new_count} more to meet minimum)")
    elif new_count <= 5:
        print(f"Progress: {new_count}/5 goals (within target range)")
    else:
        print(f"Progress: {new_count} goals (exceeded target - great work!)")
    
    input("Press Enter to continue...")

def view_improvement_goals():
    """F6 - View Improvement Goals"""
    print("\n=== IMPROVEMENT GOALS ===")
    
    if not os.path.exists(IMPROVEMENTS_FILE):
        print("No improvement goals found.")
        print("Homework target: 3-5 goals")
        input("Press Enter to continue...")
        return
    
    with open(IMPROVEMENTS_FILE, 'r') as f:
        lines = f.readlines()
    
    if not lines:
        print("No improvement goals found.")
        print("Homework target: 3-5 goals")
        input("Press Enter to continue...")
        return
    
    goal_count = len([line for line in lines if line.strip()])
    
    for line in lines:
        if line.strip():
            parts = line.strip().split(" | ")
            if len(parts) >= 3:
                print(f"\n{parts[0]}")  # Goal number
                print(f"Timestamp: {parts[1]}")
                print(f"Goal: {parts[2]}")
                print("-" * 40)
    
    # Show homework progress
    print(f"\nTotal goals: {goal_count}")
    print("Homework target: 3-5 goals")
    
    if goal_count < 3:
        print(f"⚠️  Need {3 - goal_count} more goals to meet minimum requirement")
    elif goal_count <= 5:
        print("✓ Within target range!")
    else:
        print("✓ Exceeded target - excellent work!")
    
    input("Press Enter to continue...")

def show_class_dashboard():
    """F7 - Class Dashboard"""
    print("\n=== CLASS DASHBOARD ===")
    
    # Count reports
    report_count = 0
    if os.path.exists(REPORTS_FILE):
        with open(REPORTS_FILE, 'r') as f:
            lines = f.readlines()
        report_count = len([line for line in lines if line.strip()])
    
    # Count reviews
    review_count = 0
    if os.path.exists(REVIEWS_FILE):
        with open(REVIEWS_FILE, 'r') as f:
            lines = f.readlines()
        review_count = len([line for line in lines if line.strip()])
    
    # Count goals
    goal_count = 0
    if os.path.exists(IMPROVEMENTS_FILE):
        with open(IMPROVEMENTS_FILE, 'r') as f:
            lines = f.readlines()
        goal_count = len([line for line in lines if line.strip()])
    
    print(f"📊 TOTALS:")
    print(f"   Reports submitted: {report_count}")
    print(f"   Peer reviews: {review_count}")
    print(f"   Improvement goals: {goal_count}")
    
    # Progress bar for homework goals (3-5 target)
    print(f"\n📈 HOMEWORK PROGRESS (Goals):")
    target_min = 3
    target_max = 5
    
    if goal_count == 0:
        progress_bar = "[ ]"
        status = "Not started"
    elif goal_count < target_min:
        filled = int((goal_count / target_min) * 10)
        progress_bar = f"[{'█' * filled}{'░' * (10 - filled)}]"
        status = f"In progress ({goal_count}/{target_min})"
    elif goal_count <= target_max:
        progress_bar = "[██████████]"
        status = f"Complete ({goal_count}/{target_max})"
    else:
        progress_bar = "[██████████]"
        status = f"Exceeded ({goal_count}/{target_max})"
    
    print(f"   {progress_bar} {status}")
    
    # OWASP reference for instructor
    print(f"\n🔗 INSTRUCTOR REFERENCE:")
    print("   OWASP Vulnerability Disclosure: https://owasp.org/www-community/Vulnerability_Disclosure")
    print("   Session: Day 13 — Project 1 Submission & Review")
    
    input("\nPress Enter to continue...")

def show_main_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("   DAY 13: SUBMISSION & REVIEW SYSTEM")
    print("="*50)
    print("1. Submit Report")
    print("2. View All Reports")
    print("3. Add Peer Review")
    print("4. View All Reviews")
    print("5. Add Improvement Goal")
    print("6. View Improvement Goals")
    print("7. Class Dashboard")
    print("8. Exit")
    print("="*50)

def main():
    """Main program loop"""
    # Ensure data files exist
    ensure_files_exist()
    
    print("Welcome to the Cybersecurity Training Submission & Review System!")
    print("Day 13 - Project 1: Report Management")
    
    while True:
        show_main_menu()
        
        choice = input("Select an option (1-8): ").strip()
        
        if choice == '1':
            submit_report()
        elif choice == '2':
            view_all_reports()
        elif choice == '3':
            add_peer_review()
        elif choice == '4':
            view_all_reviews()
        elif choice == '5':
            add_improvement_goal()
        elif choice == '6':
            view_improvement_goals()
        elif choice == '7':
            show_class_dashboard()
        elif choice == '8':
            print("\n👋 Thank you for using the Submission & Review System!")
            print("All your data has been saved to:")
            print(f"  • {REPORTS_FILE}")
            print(f"  • {REVIEWS_FILE}")
            print(f"  • {IMPROVEMENTS_FILE}")
            break
        else:
            print("\n❌ Invalid choice! Please select 1-8.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()