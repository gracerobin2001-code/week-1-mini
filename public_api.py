import json, requests, sys, os
from datetime import datetime
from pathlib import Path

print("🐍 Python:", sys.version)
print("📂 CWD:", os.getcwd())

def main():
    url = "https://catfact.ninja/fact"
    print("🌐 GET", url)
    try:
        r = requests.get(url, timeout=15)
        print("✅ Status:", r.status_code)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        print("❌ Request failed:", repr(e))
        return

    out_dir = Path("out")
    print("📁 Ensuring folder:", out_dir.resolve())
    out_dir.mkdir(exist_ok=True)

    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = out_dir / f"catfact-{ts}.json"
    try:
        with out_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("💾 Saved:", out_path.resolve())
    except Exception as e:
        print("❌ Write failed:", repr(e))

if __name__ == "__main__":
    main()


# Python
__pycache__/
*.pyc

# Virtual env
.venv/

# Output
out/

# Secrets / local config
.env

# VS Code
.vscode/
