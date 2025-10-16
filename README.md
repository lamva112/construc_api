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
- `DATA_FILE` (optional): path to JSON file (preferred). Defaults to `data.json` if present.
- `CSV_FILE` (optional): path to CSV. Used if `DATA_FILE` is not set and `data.json` not found.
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

### GitHub Actions (CI)

A basic CI workflow is included at `.github/workflows/ci.yml`:
- Installs Python 3.11, dependencies
- Starts app on port 8000 and smoke-tests `/health` and `/api/data`

Trigger: on push/PR to `main`.

### Deploy to Render (free tier)

1. Push repo lên GitHub.
2. Vào Render, tạo dịch vụ Web mới → Connect GitHub repo này.
3. Runtime: Python. Build command:
   ```bash
   pip install -r requirements.txt
   ```
   Start command:
   ```bash
   gunicorn -w 2 -b 0.0.0.0:${PORT} app:app
   ```
   (Hoặc Render tự nhận `Procfile`.)
4. Add env (tuỳ chọn): `DATA_FILE` nếu dùng JSON riêng, hoặc `CSV_FILE` nếu dùng CSV.
5. Deploy. Render sẽ cung cấp URL public như `https://<service>.onrender.com`.

Gợi ý: chọn plan free. Render có sleep khi idle, phù hợp cho demo API.


