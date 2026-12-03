# Version 2 — Victory Edition

Extract the ZIP, then copy the contents of Bushra-profile-v2 into your existing local Bushra-profile repository. Replace matching files. Keep your existing .git directory. Do not initialize Git again.

```powershell
git pull --rebase origin main
git add .
git commit -m "Upgrade profile to Victory Edition v2"
git push origin main
```

Run the dashboard workflow from GitHub Actions to fetch live public statistics. If GitHub GraphQL rejects the workflow token, the calendar remains unavailable rather than displaying fabricated counts. The static victory hero and portrait are embedded in regenerated SVG cards. The three original Version 1 custom GIFs are unchanged.
