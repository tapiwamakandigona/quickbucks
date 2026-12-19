# Website recovery (not a web ledger)

The old domain returned Vercel `404 DEPLOYMENT_NOT_FOUND` on 2026-12-19.
There is no web target in this repository. The Android app uses local Drift /
SQLite storage; Appwrite backup remains unimplemented. Do not introduce a
replacement financial backend or imply the website can recover records.

`site/` is dependency-free, read-only recovery help. It accepts no payments,
sign-ins, personal information or backup uploads. It links the existing v1.4.1
release rather than silently installing/releasing new Android code.

## Hosting settings

Vercel framework: **Other** (`null`); repository root: **.**; build command:
**empty**; install command: **empty**; output directory: **site**. No environment
variables, functions or external APIs. `vercel.json` is authoritative. Legacy
paths display the same honest notice; the stylesheet remains a static asset.
No deploy or domain change is included in this code change.

This is non-commercial help for a personal Android tool, not a payment-taking
site. Do not enable commercial use on a Vercel Hobby project.

## Design

Content order: website limits → prevent deletion → backup steps → restoration
limits → existing release. The main action jumps to backup help, not a download.
Mood: calm, trustworthy. Considered a green status dashboard, a download-first
page and a protective help notice; the help notice avoids pretending a service
is running. References: GOV.UK's explicit warning/help hierarchy and Basecamp's
plain-language warmth, with the existing QuickBucks "Ledger on Paper" palette
from `app/lib/theme.dart`. No invented balance, mock ledger or promotional art.
Tokens: 8px rhythm; type 15/18/20/24/28/40/48px; green #175E33,
paper #F7F3EA, ink #23201A, warning #F5E7C2/#453400; 12px action radius;
zero shadows on content. System sans avoids remote-font dependencies.

## Checks

`python -m unittest discover -s tests -v` checks no data collection, local
anchors, essential safety guidance and static hosting configuration.
Serve with `python -m http.server 8080 --directory site` for visual checks.
The Android money logic is untouched. Existing Flutter/Dart CI remains required.
Device-level backup/restore and APK installation are not verified by this page.
