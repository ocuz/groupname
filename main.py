import requests, time

GROUP_NAMES_FILE = 'names.txt'
ICON_FILE = 'LUKAR.png'
COOKIE = input("Enter your .ROBLOSECURITY cookie: ").strip()
WEBHOOK_URL = input("Enter your webhook URL: ").strip()
VALID_NAMES_FILE = 'valids.txt'

def get_csrf_token(cookie):
    resp = requests.post(
        "https://auth.roblox.com/v2/logout",
        headers={"Cookie": cookie},
        timeout=10
    )
    return resp.headers["x-csrf-token"]

def send_webhook(name):
    requests.post(WEBHOOK_URL, json={"content": f"{name} is valid"})

with open(GROUP_NAMES_FILE) as f:
    names = [line.strip() for line in f if line.strip()]

for name in names:
    try:
        token = get_csrf_token(COOKIE)
        files = {'icon': (ICON_FILE, open(ICON_FILE, 'rb'), 'image/png')}
        data = {'name': name, 'description': 'try', 'publicGroup': 'true'}
        headers = {'Cookie': COOKIE, 'x-csrf-token': token}

        resp = requests.post(
            "https://groups.roblox.com/v1/groups/create",
            files=files,
            data=data,
            headers=headers,
            timeout=15
        )

        if resp.status_code == 403:
            send_webhook(name)
            with open(VALID_NAMES_FILE, 'a') as vf:
                vf.write(name + '\n')
        elif resp.status_code == 409:
            pass
        elif resp.status_code == 429:
            time.sleep(5)
            names.insert(0, name)
    except Exception:
        time.sleep(2)
        names.insert(0, name)
