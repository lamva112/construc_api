## CSV API (Flask)

Simple Flask API that returns data from `DSDuAnDuDieuKienHuyDongVon.csv`.

### Run locally

```bash
cd /Users/buikhaclam/Documents/construc_api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Start dev server
python app.py

# Test
curl "http://127.0.0.1:5000/"            # overview & endpoints
curl "http://127.0.0.1:5000/health"
curl "http://127.0.0.1:5000/api/data"     # default: return all data
curl "http://127.0.0.1:5000/api/data?offset=0&limit=5"
```

Environment variables:
- `CSV_FILE` (optional): path to CSV. Defaults to the CSV in repo.
- `PORT` (optional): server port (default 5000).

### Deploy to GitHub (source hosting)

```bash
cd /Users/buikhaclam/Documents/construc_api
git init
git add .
git commit -m "Initial CSV API"
git branch -M main
git remote add origin git@github.com:<your-username>/construc_api.git
git push -u origin main
```

### Deploy to GitHub Codespaces (easy cloud run)

1. Push to GitHub as above.
2. On the repo page, click "Code" → "Codespaces" → "Create codespace on main".
3. In the terminal:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Expose port 5000 and open the forwarded URL.

### Production-style run (optional)

```bash
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```


