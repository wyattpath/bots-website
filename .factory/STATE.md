# Factory state - bots-website

Max 50 lines. Agent-maintained memory. The executor trims the oldest log lines.

## Tried and failed

## Rejected ideas

## Deferred and parked

## Notes for next run
- 2026-12-20 Perf risk: index.html loads the Tailwind Play CDN script (cdn.tailwindcss.com), which hurts mobile Lighthouse. Fixing it needs a precompiled CSS file, which may count as a build step, so ask the owner first.
- 2026-12-20 img/bg_blurred.JPG (146KB) is not referenced in index.html. Removal candidate once the owner confirms.
- 2026-12-20 Run Lighthouse once the CI check exists to get a baseline.

## Log
