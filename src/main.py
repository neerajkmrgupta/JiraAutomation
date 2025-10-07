import os
import pandas as pd
from jira import JIRA
from dotenv import load_dotenv
from tkinter import Tk
from tkinter.filedialog import askopenfilename
from tqdm import tqdm

# Hide the root Tk window
Tk().withdraw()

# Ask user to select the .env file
env_path = askopenfilename(title="Select your config.env file", filetypes=[("Env Files", "*.env")])
if not env_path:
    print("No env file selected. Exiting...")
    exit()

load_dotenv(env_path)

# Ask user to select the Excel file
excel_path = askopenfilename(title="Select your Excel file", filetypes=[("Excel Files", "*.xlsx *.xls")])
if not excel_path:
    print("No Excel file selected. Exiting...")
    exit()

# Read JIRA credentials from selected env
JIRA_URL = os.getenv("JIRA_URL")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")
JIRA_PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")

if not all([JIRA_URL, JIRA_EMAIL, JIRA_API_TOKEN, JIRA_PROJECT_KEY]):
    print("One or more environment variables are missing. Check your .env file.")
    exit()

# Create JIRA client
try:
    jira = JIRA(
        server=JIRA_URL,
        basic_auth=(JIRA_EMAIL, JIRA_API_TOKEN)
    )
    print(f"✅ Connected to JIRA as: {jira.current_user()}")
except Exception as e:
    print(f"❌ Failed to connect to JIRA: {e}")
    exit()

# Read Excel
try:
    df = pd.read_excel(excel_path)
except Exception as e:
    print(f"❌ Failed to read Excel file: {e}")
    exit()

# Check required columns
required_columns = ['Summary', 'Description', 'IssueType', 'Priority']
for col in required_columns:
    if col not in df.columns:
        print(f"❌ Missing required column in Excel: {col}")
        exit()

# Create issues
for index, row in tqdm(df.iterrows(), total=len(df), desc="Creating JIRA issues"):
    issue_dict = {
        'project': {'key': JIRA_PROJECT_KEY},
        'summary': row['Summary'],
        'description': row['Description'],
        'issuetype': {'name': row['IssueType']},
        'priority': {'name': row['Priority']}
        # 'assignee' omitted for now
    }

    try:
        issue = jira.create_issue(fields=issue_dict)
        print(f"✅ Created issue: {issue.key} - {row['Summary']}")
    except Exception as e:
        print(f"❌ Failed to create issue '{row['Summary']}': {e}")

print("🎉 All tasks processed!")