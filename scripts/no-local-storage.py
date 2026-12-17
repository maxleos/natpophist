# Post-render step: stop Quarto's tabset code from writing an empty entry to the
# visitor's local storage on every page view (the site has no tabsets). The privacy
# notice states that a normal visit stores nothing in the browser, so the build
# fails if the expected code is not found (for example after a Quarto update).
import os, pathlib, sys
out = pathlib.Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
old = 'localStorage.setItem("quarto-persistent-tabsets-data", "{}");\n      return {};'
new = 'return {};'
files = list(out.glob("site_libs/quarto-html/quarto*.js"))
patched = 0
for f in files:
    s = f.read_text(encoding="utf-8")
    if old in s:
        f.write_text(s.replace(old, new), encoding="utf-8")
        patched += 1
    elif 'localStorage.setItem("quarto-persistent-tabsets-data", "{}")' in s:
        sys.exit(f"no-local-storage: unexpected code in {f}; patch not applied")
if patched == 0:
    sys.exit("no-local-storage: quarto.js not found or pattern changed; patch not applied")
print(f"no-local-storage: patched {patched} file(s)")
