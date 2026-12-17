# Post-render step: stop Quarto's tabset code from writing an empty entry to the
# visitor's local storage on every page view (the site has no tabsets). The privacy
# notice states that a visit stores nothing in the browser, so the build fails if
# the expected code is not found (for example after a Quarto update).
import os, pathlib, re, sys
out = pathlib.Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
pat = re.compile(r'localStorage\.setItem\(\s*"quarto-persistent-tabsets-data"\s*,\s*"\{\}"\s*\);\s*')
patched = 0
for f in out.glob("site_libs/**/*.js"):
    s = f.read_text(encoding="utf-8")
    s2, n = pat.subn("", s)
    if n:
        f.write_text(s2, encoding="utf-8")
        patched += n
if patched == 0:
    sys.exit("no-local-storage: Quarto's tabset storage code not found; patch not applied")
print(f"no-local-storage: removed {patched} local-storage write(s)")
