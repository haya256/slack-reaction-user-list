#!/usr/bin/env python3
"""
Slack message reaction user list
Usage: python reaction_users.py <permalink_url>
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request


SLACK_API_BASE = "https://slack.com/api"


def slack_get(method: str, token: str, params: dict) -> dict:
    url = f"{SLACK_API_BASE}/{method}?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req) as res:
        data = json.loads(res.read())
    if not data.get("ok"):
        raise RuntimeError(f"Slack API error: {data.get('error')}")
    return data


def parse_permalink(url: str) -> tuple[str, str]:
    match = re.search(r"/archives/([A-Z0-9]+)/p(\d+)", url)
    if not match:
        raise ValueError(f"Invalid Slack permalink URL: {url}")
    channel_id = match.group(1)
    raw_ts = match.group(2)
    timestamp = raw_ts[:-6] + "." + raw_ts[-6:]
    return channel_id, timestamp


def get_display_name(token: str, user_id: str, cache: dict) -> str:
    if user_id in cache:
        return cache[user_id]
    try:
        data = slack_get("users.info", token, {"user": user_id})
        profile = data["user"]["profile"]
        name = profile.get("display_name") or profile.get("real_name") or user_id
    except RuntimeError:
        name = user_id
    cache[user_id] = name
    return name


def main():
    if len(sys.argv) < 2:
        print("Usage: python reaction_users.py <slack_permalink_url>")
        sys.exit(1)

    permalink = sys.argv[1]
    token = os.environ.get("SLACK_TOKEN")
    if not token:
        print("Error: SLACK_TOKEN environment variable is not set.")
        sys.exit(1)

    try:
        channel_id, timestamp = parse_permalink(permalink)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    try:
        response = slack_get("reactions.get", token, {
            "channel": channel_id,
            "timestamp": timestamp,
            "full": "true",
        })
    except RuntimeError as e:
        print(e)
        sys.exit(1)

    reactions = response.get("message", {}).get("reactions", [])
    if not reactions:
        print("No reactions found on this message.")
        return

    user_cache: dict[str, str] = {}
    print(f"Reactions on: {permalink}\n")
    for reaction in reactions:
        emoji = reaction["name"]
        count = reaction["count"]
        names = [get_display_name(token, uid, user_cache) for uid in reaction.get("users", [])]
        print(f":{emoji}: ({count})")
        for name in names:
            print(f"  - {name}")
        print()


if __name__ == "__main__":
    main()
