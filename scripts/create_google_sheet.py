"""
Higgsfield Generation Log - Google Sheet Creator
Run this script to sync Higgsfield generation data to Google Sheets.
Requires: pip install gspread google-auth google-auth-oauthlib requests
"""
import json, requests, glob, time
from datetime import datetime
from collections import defaultdict

# Configuration
TOOL_RESULTS_DIR = "/root/.claude/projects/-home-user-claude/22684603-b30d-44d8-a370-1383632fac4e/tool-results"
TOKEN_FILE = "/root/.google_token.json"
SPREADSHEET_ID = "1SaCJv8O0LPppFp7m6AC6WvYuXqqF_xjWwVMIGk9NFuQ"
SPREADSHEET_URL = f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit"

def get_headers():
    with open(TOKEN_FILE) as f:
        token_data = json.load(f)
    # Refresh token if needed
    with open("/root/.claude/uploads/22684603-b30d-44d8-a370-1383632fac4e/9399afde-client_secret_817017554484ct7bje0auo06k6p8gsbeqd3u3mjqda6r.apps.googleusercontent.com.json") as f:
        secrets = json.load(f)['installed']
    resp = requests.post('https://oauth2.googleapis.com/token', data={
        'refresh_token': token_data['refresh_token'],
        'client_id': secrets['client_id'],
        'client_secret': secrets['client_secret'],
        'grant_type': 'refresh_token'
    })
    new_token = resp.json().get('access_token', token_data['access_token'])
    return {'Authorization': f'Bearer {new_token}', 'Content-Type': 'application/json'}

def ts_to_date(ts):
    return datetime.fromtimestamp(ts).strftime('%Y-%m-%d %H:%M:%S') if ts else ''

def get_prompt(item):
    params = item.get('params', {})
    prompt = params.get('prompt', params.get('text', ''))
    return str(prompt)[:500] if prompt else ''

def get_result_url(item):
    results = item.get('results', {})
    if isinstance(results, dict):
        return results.get('rawUrl', results.get('minUrl', ''))
    elif isinstance(results, list) and results:
        r = results[0]
        return r.get('rawUrl', r.get('url', '')) if isinstance(r, dict) else ''
    return ''

def load_all_items():
    files = sorted(glob.glob(f"{TOOL_RESULTS_DIR}/mcp-098be277-4e8d-4ad8-a783-5bf616d56132-show_generations-*.txt"))
    all_items = []
    seen_ids = set()
    for f in files:
        with open(f) as fp:
            data = json.load(fp)
        for item in data['items']:
            if item['id'] not in seen_ids:
                seen_ids.add(item['id'])
                all_items.append(item)
    all_items.sort(key=lambda x: x.get('createdAt', 0), reverse=True)
    return all_items

if __name__ == '__main__':
    print(f"Spreadsheet URL: {SPREADSHEET_URL}")
    print("Script ready - implement sync logic as needed")
