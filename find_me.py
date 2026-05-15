#!/usr/bin/env python3
import requests
import sys
import re
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import quote_plus
from datetime import datetime

G = '\033[92m'
R = '\033[91m'
Y = '\033[93m'
C = '\033[96m'
RES = '\033[0m'

print(f"""{C}
============================================================
                    FIND ME v8.0
                 ULTIMATE EDITION
============================================================
{RES}""")

PLATFORMS = {
    # Social Media
    "Instagram": "https://www.instagram.com/{}",
    "TikTok": "https://www.tiktok.com/@{}",
    "Snapchat": "https://www.snapchat.com/add/{}",
    "Twitter": "https://twitter.com/{}",
    "Facebook": "https://www.facebook.com/{}",
    "LinkedIn": "https://www.linkedin.com/in/{}",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Reddit": "https://www.reddit.com/user/{}",
    "Tumblr": "https://{}.tumblr.com",
    "YouTube": "https://www.youtube.com/@{}",
    "Twitch": "https://www.twitch.tv/{}",
    "Telegram": "https://t.me/{}",
    "Discord": "https://discord.com/users/{}",
    "Signal": "https://signal.me/#/{}",
    "VK": "https://vk.com/{}",
    "WhatsApp": "https://wa.me/{}",
    "WeChat": "https://weixin.qq.com/{}",
    "Threads": "https://www.threads.net/@{}",
    "BlueSky": "https://bsky.app/profile/{}",
    
    # Development
    "GitHub": "https://github.com/{}",
    "GitLab": "https://gitlab.com/{}",
    "BitBucket": "https://bitbucket.org/{}/",
    "StackOverflow": "https://stackoverflow.com/users/{}",
    "HackerRank": "https://www.hackerrank.com/{}",
    "LeetCode": "https://leetcode.com/{}",
    "CodeWars": "https://www.codewars.com/users/{}",
    "Replit": "https://replit.com/@{}",
    "CodePen": "https://codepen.io/{}",
    "DevTo": "https://dev.to/{}",
    "Medium": "https://medium.com/@{}",
    "Hashnode": "https://hashnode.com/@{}",
    
    # Gaming
    "Steam": "https://steamcommunity.com/id/{}",
    "Roblox": "https://www.roblox.com/user.aspx?username={}",
    "Minecraft": "https://namemc.com/profile/{}",
    "Fortnite": "https://fortnitetracker.com/profile/all/{}",
    "Apex": "https://apex.tracker.gg/profile/all/{}",
    "Valorant": "https://tracker.gg/valorant/profile/{}",
    "CSGO": "https://csgostats.gg/player/{}",
    "PUBG": "https://pubg.op.gg/user/{}",
    "FreeFire": "https://ff.garena.com/profile/{}",
    "MobileLegends": "https://mobilelegends.com/profile/{}",
    "ClashOfClans": "https://clashofclans.com/profile/{}",
    "BrawlStars": "https://brawlstats.com/profile/{}",
    
    # Content
    "Patreon": "https://www.patreon.com/{}",
    "Quora": "https://www.quora.com/profile/{}",
    "Pastebin": "https://pastebin.com/u/{}",
    "Linktree": "https://linktr.ee/{}",
    "AboutMe": "https://about.me/{}",
    "HackerNews": "https://news.ycombinator.com/user?id={}",
    "ProductHunt": "https://www.producthunt.com/@{}",
    "Keybase": "https://keybase.io/{}",
    "Gravatar": "https://en.gravatar.com/{}",
    
    # Blogs
    "WordPress": "https://{}.wordpress.com",
    "Blogger": "https://{}.blogspot.com",
    "LiveJournal": "https://{}.livejournal.com",
    
    # Dating
    "Tinder": "https://tinder.com/@{}",
    "Bumble": "https://bumble.com/{}",
    "OKCupid": "https://okcupid.com/profile/{}",
    
    # Other
    "Trello": "https://trello.com/{}",
    "VSCO": "https://vsco.co/{}",
    "Flickr": "https://www.flickr.com/people/{}",
    "Imgur": "https://imgur.com/user/{}",
    "DeviantArt": "https://www.deviantart.com/{}",
    "Behance": "https://www.behance.net/{}",
    "Dribbble": "https://dribbble.com/{}",
    "SoundCloud": "https://soundcloud.com/{}",
    "Spotify": "https://open.spotify.com/user/{}",
    "Bandcamp": "https://bandcamp.com/{}",
}

SEARCH_ENGINES = {
    "Google": "https://www.google.com/search?q={}",
    "Bing": "https://www.bing.com/search?q={}",
    "Yandex": "https://yandex.com/search/?text={}",
    "DuckDuckGo": "https://duckduckgo.com/?q={}",
    "Yahoo": "https://search.yahoo.com/search?p={}",
    "Baidu": "https://www.baidu.com/s?wd={}",
    "Qwant": "https://www.qwant.com/?q={}",
    "StartPage": "https://www.startpage.com/sp/search?query={}",
    "Ecosia": "https://www.ecosia.org/search?q={}",
    "Brave": "https://search.brave.com/search?q={}",
    "You": "https://you.com/search?q={}",
    "Mojeek": "https://www.mojeek.com/search?q={}",
    "Swisscows": "https://swisscows.com/web?query={}",
    "Gibiru": "https://gibiru.com/results.html?q={}",
    "Yep": "https://yep.com/search?q={}",
    "Presearch": "https://presearch.com/search?q={}",
    "Ask": "https://www.ask.com/web?q={}",
    "AOL": "https://search.aol.com/aol/search?q={}",
    "Naver": "https://search.naver.com/search.naver?query={}",
    "Sogou": "https://www.sogou.com/web?query={}",
    "Seznam": "https://search.seznam.cz/?q={}",
    "Lycos": "https://search.lycos.com/web/?q={}",
    "Dogpile": "https://www.dogpile.com/serp?q={}",
    "WebCrawler": "https://www.webcrawler.com/serp?q={}",
    "MetaGer": "https://metager.org/meta/meta.ger3?eingabe={}",
    "Searx": "https://searx.info/search?q={}",
}

def check(username, platform, url_template):
    url = url_template.format(username)
    try:
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            return (platform, url, True)
        return (platform, url, False)
    except:
        return (platform, url, False)

def search_engine_query(name, url_template, username):
    url = url_template.format(quote_plus(username))
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', r.text)
            phones = re.findall(r'(?:0[67](?!0{8})\d{8}|\+212[67](?!0{8})\d{8}|00212[67](?!0{8})\d{8})', r.text)
            return (name, True, set(emails), set(phones))
    except:
        pass
    return (name, False, set(), set())

if len(sys.argv) < 2:
    print(f"{R}Usage: python find_me.py <username>{RES}")
    print(f"{Y}Example: python find_me.py jamalnapolitano{RES}")
    sys.exit(1)

username = sys.argv[1]
print(f"{Y}[*] Target: {username}{RES}\n")

# Scan platforms
results = []
count = 0
total = len(PLATFORMS)
print(f"{Y}[*] Scanning {total} platforms...{RES}\n")

with ThreadPoolExecutor(max_workers=80) as executor:
    futures = [executor.submit(check, username, p, u) for p, u in PLATFORMS.items()]
    for future in as_completed(futures):
        platform, url, found = future.result()
        if found:
            count += 1
            results.append((platform, url))
            print(f"{G}[{count:03d}] {platform}: {url}{RES}")

print(f"\n{G}[+] Found {count} accounts{RES}")

# Search engines
print(f"\n{Y}[*] Searching {len(SEARCH_ENGINES)} search engines...{RES}")
all_emails = set()
all_phones = set()

with ThreadPoolExecutor(max_workers=30) as executor:
    futures = [executor.submit(search_engine_query, n, u, username) for n, u in SEARCH_ENGINES.items()]
    for future in as_completed(futures):
        name, success, emails, phones = future.result()
        if success:
            all_emails.update(emails)
            all_phones.update(phones)
            print(f"{G}[✓] {name}: {len(emails)} emails, {len(phones)} phones{RES}")
        else:
            print(f"{R}[✗] {name}: Failed{RES}")

# Save report
filename = f"osint_{username}.txt"
with open(filename, 'w', encoding='utf-8') as f:
    f.write(f"FIND ME v8.0 - Report\n")
    f.write(f"Target: {username}\n")
    f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write("="*60 + "\n\n")
    f.write(f"Accounts Found: {count}\n")
    f.write("-"*40 + "\n")
    for i, (p, u) in enumerate(results, 1):
        f.write(f"{i}. {p}: {u}\n")
    if all_emails:
        f.write(f"\nEmails: {len(all_emails)}\n")
        f.write("-"*40 + "\n")
        for e in all_emails:
            f.write(f"  {e}\n")
    if all_phones:
        f.write(f"\nPhones: {len(all_phones)}\n")
        f.write("-"*40 + "\n")
        for p in all_phones:
            f.write(f"  {p}\n")

print(f"\n{G}[+] Report saved: {filename}{RES}")
print(f"\n{G}{'='*50}{RES}")
print(f"{G}[✓] Accounts: {count}/{total}{RES}")
print(f"{G}[✓] Emails: {len(all_emails)}{RES}")
print(f"{G}[✓] Phones: {len(all_phones)}{RES}")
print(f"{G}[✓] Completed{RES}")
print(f"{G}{'='*50}{RES}")
