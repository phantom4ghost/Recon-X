#!/usr/bin/env python3
import os
import re
import shutil
import urllib.request

REPO = "phantom4ghost/Recon-X"
TOOL = "reconx.py"
BASE = os.path.dirname(os.path.abspath(__file__))
TOOL_PATH = os.path.join(BASE, TOOL)


def parse(version):
    return tuple(int(x) for x in re.findall(r"\d+", version))


def local_version():
    try:
        with open(TOOL_PATH, encoding="utf-8") as f:
            m = re.search(r'^VERSION\s*=\s*"([\d.]+)"', f.read(), re.M)
        return m.group(1) if m else None
    except FileNotFoundError:
        return None


def latest_tag():
    url = f"https://github.com/{REPO}/releases/latest"
    req = urllib.request.Request(
        url, method="HEAD", headers={"User-Agent": "reconx-updater"}
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        final = r.geturl()
    if "/tag/" not in final:
        raise ValueError("No release found")
    return final.rsplit("/tag/", 1)[1]


def update(tag):
    url = f"https://raw.githubusercontent.com/{REPO}/{tag}/{TOOL}"
    req = urllib.request.Request(url, headers={"User-Agent": "reconx-updater"})
    with urllib.request.urlopen(req, timeout=20) as r:
        code = r.read().decode("utf-8")

    if "VERSION" not in code:
        raise ValueError("Downloaded file looks invalid")

    if os.path.exists(TOOL_PATH):
        shutil.copy(TOOL_PATH, TOOL_PATH + ".bak")  # backup
    with open(TOOL_PATH, "w", encoding="utf-8") as f:
        f.write(code)


def check_for_update():
    try:
        local = local_version()
        tag = latest_tag()
        latest = tag.lstrip("v")
    except Exception as e:
        print(f"Could not check for updates: {e}")
        return

    if local is None or parse(latest) > parse(local):
        print(f"New version available: v{latest} (you have v{local})")
        choice = input("Update now? (y/n): ").strip().lower()
        if choice == "y":
            try:
                update(tag)
                print(f"Updated successfully to v{latest}!")
            except Exception as e:
                print(f"Update failed: {e}")
        else:
            print("Update skipped.")
    else:
        print(f"Already updated (v{local}).")


if __name__ == "__main__":
    check_for_update()