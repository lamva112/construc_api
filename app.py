from __future__ import annotations

import csv
import json
import os
from pathlib import Path
from typing import Any, Dict, List

from flask import Flask, jsonify, request


def load_csv_records(csv_path: Path) -> List[Dict[str, Any]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found at: {csv_path}")

    # Use utf-8-sig to gracefully handle BOM if present
    with csv_path.open(mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        # Normalize headers by stripping whitespace
        if reader.fieldnames:
            reader.fieldnames = [h.strip() if isinstance(h, str) else h for h in reader.fieldnames]
        records: List[Dict[str, Any]] = []
        for row in reader:
            normalized = {
                (k.strip() if isinstance(k, str) else k): (v.strip() if isinstance(v, str) else v)
                for k, v in row.items()
            }
            records.append(normalized)
    return records

def load_json_records(json_path: Path) -> List[Dict[str, Any]]:
    if not json_path.exists():
        raise FileNotFoundError(f"JSON file not found at: {json_path}")
    with json_path.open(mode="r", encoding="utf-8") as f:
        payload = json.load(f)
    if isinstance(payload, list):
        # Expect list[dict]
        return payload
    if isinstance(payload, dict) and "data" in payload and isinstance(payload["data"], list):
        return payload["data"]
    raise ValueError("JSON must be an array of objects or have a top-level 'data' array")


def create_app() -> Flask:
    app = Flask(__name__)

    base_dir = Path(__file__).resolve().parent
    # Prefer DATA_FILE, then CSV_FILE. Defaults: data.json, else CSV fallback
    data_file_env = os.getenv("DATA_FILE")
    csv_file_env = os.getenv("CSV_FILE")

    default_json = base_dir / "data.json"
    default_csv = base_dir / "DSDuAnDuDieuKienHuyDongVon.csv"

    chosen_path = Path(data_file_env) if data_file_env else (Path(csv_file_env) if csv_file_env else (default_json if default_json.exists() else default_csv))

    if chosen_path.suffix.lower() == ".json":
        data_cache: List[Dict[str, Any]] = load_json_records(chosen_path)
    else:
        data_cache = load_csv_records(chosen_path)

    def json_response(payload: Any, status_code: int = 200) -> Any:
        return app.response_class(
            response=json.dumps(payload, ensure_ascii=False),
            status=status_code,
            mimetype="application/json; charset=utf-8",
        )

    @app.get("/")
    def index() -> Any:
        return json_response({
            "message": "CSV API",
            "endpoints": {
                "/health": "GET",
                "/api/data": "GET all by default; support offset & limit",
            }
        })

    @app.get("/health")
    def health() -> Any:
        return json_response({"status": "ok", "records": len(data_cache)})

    @app.get("/api/data")
    def get_data() -> Any:
        # Return all by default. If offset/limit provided, paginate.
        offset_param = request.args.get("offset")
        limit_param = request.args.get("limit")

        if offset_param is None and limit_param is None:
            return json_response({
                "count": len(data_cache),
                "total": len(data_cache),
                "data": data_cache,
            })

        try:
            offset = int(offset_param or "0")
            limit = int(limit_param or "0")  # 0 means "until the end"
        except ValueError:
            return json_response({"error": "offset and limit must be integers"}, 400)

        if offset < 0 or limit < 0:
            return json_response({"error": "offset and limit must be non-negative"}, 400)

        end = offset + limit if limit != 0 else None
        sliced = data_cache[offset:end]
        return json_response({
            "count": len(sliced),
            "total": len(data_cache),
            "offset": offset,
            "limit": limit,
            "data": sliced,
        })

    return app


app = create_app()


if __name__ == "__main__":
    port_str = os.getenv("PORT", "5000")
    try:
        port = int(port_str)
    except ValueError:
        port = 5000
    app.run(host="0.0.0.0", port=port, debug=True)


