# RA Tool

Prototype for OT cybersecurity asset management and assessment reporting. One self-contained HTML file with demo data stored in the browser.

## Run
Open `OT_HTML.html` in a browser. Switch roles with the selector at the top right.

## Contents
| Path | What it is |
|---|---|
| `OT_HTML.html` | The application (latest version) |
| `versions/` | Every version as a named HTML file |
| `docs/` | Personas, use cases and error management (Excel); demo report |
| `src/build-history/` | Scripts used to build earlier versions |
| `CHANGELOG.md` | What changed in each version |

## Managing changes
For each new version:
1. Save it as `versions/RA-tool_V<number>_<short-description>.html`.
2. Copy it over `OT_HTML.html`.
3. Add a row to `CHANGELOG.md`.
4. Commit as `V<number>: <what changed>` and push.

Demo data, zone grouping and conduit statuses are sample values, not from a real plant.
