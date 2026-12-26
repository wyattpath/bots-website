# Factory goals - bots-website

## Purpose
Static GitHub Pages site showcasing the owner's Discord bots.

## What "better" means
- Every bot listed has an accurate description, a working invite link and a current status.
- The page loads fast and scores 95 or above on Lighthouse accessibility and performance on mobile.
- The README explains what the site is and how it deploys.
- The site has a minimal check (HTML validation and link check) that runs in CI.

## Non-goals
- No framework migration or build step unless the owner asks.

## Off-limits (never auto-merged, PR only)
- Any change to which bots are listed or how they are described.

## Probe hints
- Script: link check, HTML validation, Lighthouse.
- Agent: only when the script finds something; this project is low priority.
