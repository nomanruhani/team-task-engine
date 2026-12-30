#!/usr/bin/env python3
"""
TDE Discord Bot (P0.9)
Discord gateway bot for reminders, grading notifications, owner approval.
Uses discord.py gateway (no IntentsPrivileged).
Usage: python3 bot/bot.py
Env: DISCORD_BOT_TOKEN, DISCORD_CHANNEL_ID
"""
import os, json, asyncio, aiohttp
from datetime import datetime

BOT_TOKEN = os.environ.get("DISCORD_BOT_TOKEN", "")
CHANNEL_ID = os.environ.get("DISCORD_CHANNEL_ID", "")

async def send_reminder(channel_id, task_id, handle, due_date):
    """Send a reminder embed."""
    url = f"https://discord.com/api/channels/{channel_id}/messages"
    payload = {
        "embeds": [{
            "title": f"Task Reminder: {task_id}",
            "description": f"Assigned to {handle}. Due: {due_date}.",
            "color": 0x5865F2,
            "footer": {"text": "Team Task Engine"},
        }]
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers={"Authorization": f"Bot {BOT_TOKEN}"}, json=payload) as r:
            return await r.json()

async def send_grade_notification(channel_id, task_id, handle, score, band):
    """Send a grading notification."""
    url = f"https://discord.com/api/channels/{channel_id}/messages"
    payload = {
        "embeds": [{
            "title": f"Graded: {task_id}",
            "description": f"{handle}: score {score:.2f} ({band})",
            "color": 0x5865F2 if band != "auto_penalty" else 0xE74C3C,
            "footer": {"text": "Team Task Engine"},
        }]
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers={"Authorization": f"Bot {BOT_TOKEN}"}, json=payload) as r:
            return await r.json()

async def send_owner_approval(channel_id, task_id, handle, score, justification):
    """Send owner approval request."""
    url = f"https://discord.com/api/channels/{channel_id}/messages"
    payload = {
        "embeds": [{
            "title": f"Owner Approval: {task_id}",
            "description": f"{handle}: score {score:.2f}\n{justification}",
            "color": 0xF1C40F,
            "footer": {"text": "Team Task Engine"},
        }]
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers={"Authorization": f"Bot {BOT_TOKEN}"}, json=payload) as r:
            return await r.json()

if __name__ == '__main__':
    print("Discord bot loaded. Set DISCORD_BOT_TOKEN and DISCORD_CHANNEL_ID.")
    print("Functions: send_reminder, send_grade_notification, send_owner_approval")
