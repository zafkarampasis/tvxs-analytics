from pathlib import Path
import webbrowser

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORTS = PROJECT_ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

html = """<!DOCTYPE html>
<html lang="el">
<head>
<meta charset="UTF-8">
<title>TVXS Executive Dashboard</title>
<style>
body{font-family:Arial,sans-serif;background:#f4f6f8;margin:40px;}
h1{color:#21c190;}
.card{
background:white;
border-radius:12px;
padding:24px;
box-shadow:0 3px 10px rgba(0,0,0,.08);
max-width:900px;
}
.small{color:#666;}
</style>
</head>
<body>
<h1>TVXS Executive Dashboard</h1>

<div class="card">
<h2>Release 0.1</h2>
<p>Το dashboard δημιουργήθηκε επιτυχώς.</p>
<p>Το επόμενο βήμα θα είναι η φόρτωση των Meta Business Suite exports και η δημιουργία KPI.</p>
<p class="small">Project: TVXS Analytics</p>
</div>

</body>
</html>
"""

output = REPORTS / "executive_dashboard.html"
output.write_text(html, encoding="utf-8")

print("="*60)
print("TVXS Executive Dashboard")
print("="*60)
print(f"Created: {output}")

try:
    webbrowser.open(output.as_uri())
except Exception:
    pass
