# RECON-X

A Python 3 CLI recon tool.

## Features
- Domain to IP lookup
- Reverse DNS lookup (coming soon)
- Port checker (coming soon)

## Requirements
- Python 3.6 or newer

## Install
```bash
git clone https://github.com/phantom4ghost/Recon-X.git
cd Recon-X
python3 -m pip install -r requirements.txt
```

On Kali Linux, if you see an "externally-managed-environment" error, use a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Run
Make the files executable (only needed once):
```bash
chmod +x reconx.py updater.py
```

Then run the tool:
```bash
./reconx.py
```

(You can also run it with `python3 reconx.py`.)

## Update
To check for a new version, run the updater:
```bash
./updater.py
```
If a newer release is available, it will ask `Update now? (y/n)`. Type `y` to update `reconx.py`. The updater only checks and updates; run the tool separately with `./reconx.py`.
