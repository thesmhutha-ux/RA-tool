# RA Tool

Prototype for OT cybersecurity asset management and assessment reporting. One self-contained HTML file with demo data stored in the browser.

## Run
Open `OT_HTML.html` in a browser. Switch roles with the selector at the top right.

## Contents
| Path | What it is |
|---|---|
| `OT_HTML.html` | The application (latest version) |
| `docs/` | Personas, use cases and error management (Excel); demo report |
| `src/build-history/` | Scripts used to build earlier versions |
| `CHANGELOG.md` | What changed in each version |

## Managing changes
1. Edit, then commit as `V<number>: <what changed>`.
2. Add the same line to the top of `CHANGELOG.md` in that commit.
3. To see an old version: `git log --oneline`, then `git show <id>:OT_HTML.html > old.html`.

Demo data, zone grouping and conduit statuses are sample values, not from a real plant.
