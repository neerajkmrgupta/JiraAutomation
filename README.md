# JIRA Automation with Python

This project automates creating JIRA issues from an Excel sheet using Python.

## Features
- Reads tasks from an Excel file
- Creates issues in a JIRA Cloud project
- Allows user to select `.env` and Excel file at runtime
- No hardcoded credentials (GDPR-compliant)
- Ready to build into a standalone executable (.exe)

## Setup

1. Clone the repo:
git clone <https://github.com/neerajkmrgupta/JiraAutomation>

2. Install Dependencies
pip install -r requirements.txt [file is present as part of repo]

3. Modify the .env file and fill in your credentials. You can keep it at the same location.

4. Excel sheet is provided in /data folder, use the same in same format and add the task details.

5. Run the script main.py to generate the task.
NOTE: You can also create a standalone executable (.exe) by using the command
"pyinstaller --onefile src/main.py" 

6. You will be asked to select the .env file and excel sheet

7. Once selected the task gets automatically added to your JIRA project.
