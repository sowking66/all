#!/usr/bin/env python3
"""用量與串接2.0 外部版後台：Python 標準庫，無需安裝套件。
啟動：APP_PASSWORD=你的密碼 python3 server.py  （預設埠 8765，可用 PORT 改）
資料存在同目錄 data.json；登入用 APP_PASSWORD，未設定時拒絕啟動（避免裸奔）。
"""
import json, os, secrets, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data.json"
PASSWORD = os.environ.get("APP_PASSWORD", "")
TOKENS = set()
EMPTY = {"items": [], "records": [], "meta": {"usagePercent": None, "usageReset": "", "extraTokens": "", "lastSync": ""}}

def load():
    if DATA.exists():
        try:
            d = json.loads(DATA.read_text(encoding="utf-8"))
            return {**EMPTY, **d, "meta": {**EMPTY["meta"], **d.get("meta", {})}}
        except Exception:
            pass
    return json.loads(json.dumps(EMPTY))

def save(d):
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")
    def authed(self):
        return self.headers.get("Authorization", "").removeprefix("Bearer ") in TOKENS
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            b = (ROOT / "static" / "index.html").read_bytes()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b); return
        if self.path == "/api/state":
            if not self.authed(): return self.send_json({"error": "未登入"}, 401)
            return self.send_json(load())
        self.send_json({"error": "not found"}, 404)
    def do_POST(self):
        try: req = self.body()
        except Exception: return self.send_json({"error": "JSON 格式錯誤"}, 400)
        if self.path == "/api/login":
            if secrets.compare_digest(str(req.get("password", "")), PASSWORD):
                t = secrets.token_urlsafe(32); TOKENS.add(t); return self.send_json({"token": t})
            return self.send_json({"error": "密碼錯誤"}, 401)
        if not self.authed(): return self.send_json({"error": "未登入"}, 401)
        d = load()
        if self.path == "/api/state":  # 整包覆寫（前端 CRUD 後送回；匯入也走這裡）
            if not isinstance(req.get("items"), list) or not isinstance(req.get("records"), list):
                return self.send_json({"error": "需要 items 與 records 陣列"}, 400)
            save({**EMPTY, **req, "meta": {**EMPTY["meta"], **req.get("meta", {})}})
            return self.send_json({"ok": True, "items": len(req["items"]), "records": len(req["records"])})
        self.send_json({"error": "not found"}, 404)

if __name__ == "__main__":
    if not PASSWORD:
        sys.exit("請先設定 APP_PASSWORD 環境變數再啟動（登入保護）")
    port = int(os.environ.get("PORT", "8765"))
    print(f"用量與串接2.0 外部版：http://127.0.0.1:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), H).serve_forever()
