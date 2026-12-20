import os, requests
from datetime import datetime, timedelta, timezone

RENAME_GRACE = timedelta(minutes=30)
NOTION_DB = "4327af3b4fc0817885c3f4a7f1fcf85f"
NH = {"Authorization": f"Bearer {os.environ['NOTION_TOKEN']}",
      "Notion-Version": "2022-06-28", "Content-Type": "application/json"}

def strava_token():
    r = requests.post("https://www.strava.com/oauth/token", data={
        "client_id": os.environ["STRAVA_CLIENT_ID"],
        "client_secret": os.environ["STRAVA_CLIENT_SECRET"],
        "refresh_token": os.environ["STRAVA_REFRESH_TOKEN"],
        "grant_type": "refresh_token"})
    r.raise_for_status()
    return r.json()["access_token"]

def strava_get(token, path, **params):
    r = requests.get(f"https://www.strava.com/api/v3/{path}",
                     headers={"Authorization": f"Bearer {token}"}, params=params)
    r.raise_for_status()
    return r.json()

def already_logged(strava_id):
    r = requests.post(f"https://api.notion.com/v1/databases/{NOTION_DB}/query",
                      headers=NH, json={"filter": {"property": "Strava ID",
                                                   "rich_text": {"equals": str(strava_id)}}})
    r.raise_for_status()
    return bool(r.json()["results"])

def text(s):
    return {"rich_text": [{"text": {"content": (s or "")[:2000]}}]}

def create_page(a):
    props = {
        "Name": {"title": [{"text": {"content": a["name"]}}]},
        "Date": {"date": {"start": a["start_date_local"]}},
        "Distance (m)": {"number": a.get("distance")},
        "Moving Time (s)": {"number": a.get("moving_time")},
        "Elevation Gain (m)": {"number": a.get("total_elevation_gain")},
        "Avg HR": {"number": a.get("average_heartrate")},
        "Strava ID": text(str(a["id"])),
        "Strava Link": {"url": f"https://www.strava.com/activities/{a['id']}"},
        "Notes": text(a.get("description")),
    }
    r = requests.post("https://api.notion.com/v1/pages", headers=NH,
                      json={"parent": {"database_id": NOTION_DB}, "properties": props})
    r.raise_for_status()

if __name__ == "__main__":
    token = strava_token()
    now = datetime.now(timezone.utc)
    after = int((now - timedelta(days=3)).timestamp())
    for s in strava_get(token, "athlete/activities", after=after, per_page=100):
        if "run" not in s.get("sport_type", s["type"]).lower():
            continue
        # Wait ~30 min after the activity ends so it can be renamed first
        start = datetime.fromisoformat(s["start_date"].replace("Z", "+00:00"))
        ended = start + timedelta(seconds=s.get("elapsed_time", 0))
        if now - ended < RENAME_GRACE:
            print("Waiting to sync", s["id"], "(too recent)")
            continue
        if already_logged(s["id"]):
            continue
        a = strava_get(token, f"activities/{s['id']}", include_all_efforts="true")
        create_page(a)
        print("Added", a["name"])
