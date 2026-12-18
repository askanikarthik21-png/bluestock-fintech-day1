# BlueStock Fintech - Day 1 Data Ingestion

## Setup (Windows PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Add company datasets

Copy all 10 provided CSV files into `data/raw/`. Keep the original filenames if possible.
For the fund master and NAV history files, filenames containing `fund_master` and
`nav_history` help the script identify them automatically.

## Run

```powershell
python data_ingestion.py
python live_nav_fetch.py
```

`live_nav_fetch.py` saves one raw CSV per scheme under `data/raw/`.

## GitHub

Create an empty repository on GitHub, then run:

```powershell
git init
git add .
git commit -m "Day 1: Data ingestion complete"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own GitHub repository URL. Do not commit credentials,
API keys, virtual environments, or private company data unless the company permits it.
