#!/usr/bin/env python3
"""Check that the Render artifact includes a recoverable Flutter Web startup."""

from pathlib import Path

root = Path("build/web")
index = root / "index.html"
bootstrap = root / "flutter_bootstrap.js"
main = root / "main.dart.js"
catalog = root / "assets/content/catalog.json"
canvaskit = root / "canvaskit/canvaskit.js"

for path in (index, bootstrap, main, catalog, canvaskit):
    if not path.is_file() or path.stat().st_size == 0:
        raise SystemExit(f"Missing/empty web release asset: {path}")

html = index.read_text(encoding="utf-8")
js = bootstrap.read_text(encoding="utf-8")
if 'id="startup"' not in html or 'id="startup-retry"' not in html:
    raise SystemExit("HTML does not provide a retryable startup screen")
if 'src="flutter_bootstrap.js"' not in html:
    raise SystemExit("HTML does not load the Flutter bootstrap")
if "$FLUTTER_BASE_HREF" in html or "{{" in js or "}}" in js:
    raise SystemExit("Flutter template placeholders remain unresolved")
if "startup.fail()" not in js or "startup.ready()" not in js:
    raise SystemExit("Bootstrap lacks failure and success handling")
if "serviceWorkerVersion" in js:
    raise SystemExit("Old service-worker strategy remains enabled")
print("Web release startup/asset smoke checks passed")
