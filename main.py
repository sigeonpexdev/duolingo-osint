import requests
import json
import os
import time
import re
from datetime import datetime

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def ts(t):
    if not t:
        return ""
    try:
        return datetime.fromtimestamp(t).strftime('%Y-%m-%d')
    except:
        return str(t)

def save(email, d):
    try:
        os.makedirs("lookups", exist_ok=True)
        n = re.sub(r'[^a-zA-Z0-9]', '_', email)
        p = f"lookups/duo_{n}_{int(time.time())}.json"
        with open(p, 'w') as f:
            json.dump(d, f, indent=2)
        print(f"[+] saved {p}")
    except:
        pass

def get_user(email):
    h = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'application/json',
        'Referer': 'https://www.duolingo.com/'
    }
    
    try:
        r = requests.get(f"https://www.duolingo.com/2017-06-30/users?email={email}", headers=h, timeout=10)
        
        if r.status_code != 200:
            return None, f"HTTP {r.status_code}"
        
        d = r.json()
        if not d.get('users'):
            return None, "not found"
        
        u = d['users'][0]
        uid = u.get('id')
        
        if not uid or uid == 0:
            p = u.get('picture', '')
            m = re.search(r'ssr-avatars/(\d+)/', p)
            if m:
                uid = m.group(1)
        
        if not uid:
            return u, "limited"
        
        time.sleep(0.3)
        
        r2 = requests.get(f"https://www.duolingo.com/2017-06-30/users/{uid}", headers=h, timeout=10)
        
        if r2.status_code == 200:
            return r2.json(), "full"
        return u, "limited"
            
    except Exception as e:
        return None, str(e)

def main():
    cls()
    
    email = input("[?] email: ").strip()
    print(f"[*] checking {email}")
    
    d, s = get_user(email)
    
    if not d and s == "not found":
        print("[-] not registered")
        return
    elif not d:
        print(f"[!] {s}")
        return
    
    print("[+] found")
    save(email, d)
    
    n = d.get('name')
    u = d.get('username')
    b = d.get('bio')
    sd = d.get('streakData', {})
    loc = d.get('location') or sd.get('updatedTimeZone')
    cr = ts(d.get('creationDate'))
    xp = d.get('totalXp')
    strk = d.get('streak')
    ev = d.get('emailVerified')
    ph = d.get('hasPhoneNumber')
    pl = d.get('hasPlus')
    xg = sd.get('xpGoal')
    ls = sd.get('longestStreak', {}).get('length', 0)
    ra = d.get('hasRecentActivity15')
    mot = d.get('motivation')
    
    g = "yes" if d.get('hasGoogleId') else "no"
    fb = "yes" if d.get('hasFacebookId') else "no"
    
    pic = d.get('picture', '')
    if pic:
        if pic.startswith('//'):
            pic = 'https:' + pic
        if not pic.endswith('/large'):
            pic += '/large'
    
    print(f"\nName: {n or 'N/A'}")
    print(f"Username: {u or 'N/A'}")
    print(f"ID: {d.get('id')}")
    
    if b:
        print(f"Bio: {b}")
    if loc:
        print(f"Location: {loc}")
    if cr:
        print(f"Created: {cr}")
    
    if ev is not None:
        print(f"Email verified: {'yes' if ev else 'no'}")
    if ph is not None:
        print(f"Phone: {'yes' if ph else 'no'}")
    if pl is not None:
        print(f"Plus: {'yes' if pl else 'no'}")
    
    print(f"Total XP: {xp or 0}")
    print(f"Streak: {strk or 0}")
    
    if ls:
        print(f"Longest streak: {ls}")
    if xg:
        print(f"Daily goal: {xg}")
    if mot:
        print(f"Motivation: {mot.capitalize()}")
    if ra is not None:
        print(f"Recent activity: {'yes' if ra else 'no'}")
    
    print(f"Social: Google [{g}] | FB [{fb}]")
    
    courses = d.get('courses', [])
    if courses:
        langs = []
        tc = 0
        for c in courses:
            l = c.get('learningLanguage')
            x = c.get('xp')
            crs = c.get('crowns', 0)
            tc += crs
            if l and x:
                langs.append(f"{l.upper()} ({x} XP, {crs} crowns)")
        if langs:
            print(f"Learning: {', '.join(langs[:5])}")
            if tc:
                print(f"Total crowns: {tc}")
    
    if pic:
        print(f"Picture: {pic}")
    
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] stopped")
