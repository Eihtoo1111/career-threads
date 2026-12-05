# Career Threads Management System

A Power Apps canvas app for Seneca Polytechnic's Career Threads program. Staff use it to hand out free professional clothing to students and alumni, take in donations, track inventory and run audits. Each student has per-semester limits.

> **Project rule: do not change the foundation.**
> - Keep the five SharePoint lists: Programs, Students, Products, Transactions, Inventory.
> - **Transactions is the source of truth.**
> - Don't redesign anything or add lists unless it is critically justified.
> - Don't change the data connections; they were already fixed.

## Links

| | |
|---|---|
| Play | https://apps.powerapps.com/play/e/default-eb34f74a-58e7-4a8b-9e59-433e4c412757/a/d4feb6bb-8f0a-479c-b3c9-4277aeda2806?tenantId=eb34f74a-58e7-4a8b-9e59-433e4c412757 |
| Edit (Studio) | https://make.powerapps.com/e/Default-eb34f74a-58e7-4a8b-9e59-433e4c412757/canvas/?action=edit&app-id=%2Fproviders%2FMicrosoft.PowerApps%2Fapps%2Fd4feb6bb-8f0a-479c-b3c9-4277aeda2806 |
| App ID | `d4feb6bb-8f0a-479c-b3c9-4277aeda2806` |
| Environment | `Default-eb34f74a-58e7-4a8b-9e59-433e4c412757` (Seneca tenant) |
| Owner | Ren Wynter |
| Snapshot in this repo | Published v131 + the Seneca restyle (saved draft, not yet published), 2026-12-05 |

Studio allows only one editor at a time, so coordinate before you open the app for editing.

## Repository layout

```
README.md                  this file
BACKLOG.md                 to-do list: the team's items plus issues found in code review, prioritized
docs/
  data-model.md            the lists, their columns, business rules and limits
  connections-check.md     connection verification (2026-12-05), with no changes made
  status.md                current progress, screen by screen
  style-guide.md           Seneca colours, fonts and building blocks used in the app
tools/
  restyle.py               applies the style guide to exported screen YAML
  redesign.py              Home tiles + 2-column Register form (run after restyle.py)
src/
  screens/*.pa.yaml        app source exported from v131 (App formulas + every screen)
  AppCheckerResult.sarif   App Checker output for v131 (delegation, accessibility, etc.)
  references/              data source definitions and the msapp header
```

## Screens

Home → Register Student · Checkout · Intake · Inventory · Audit · Reports · Return

## Updating the source snapshot

The source in `src/` is a read-only snapshot. Power Apps is still where the app lives. To refresh the snapshot:

1. Go to make.powerapps.com, open the app's **⋯**, choose **Export package**, and download the zip.
2. Unzip it. Then unzip `Microsoft.PowerApps/apps/<id>/*.msapp` (it is a zip too).
3. Copy `Src/*.pa.yaml` into `src/screens/` and `AppCheckerResult.sarif` into `src/`.
4. Commit with the version number in the message, for example `Snapshot v132`.

Don't commit the `.zip` or `.msapp` files. `.gitignore` excludes them.
