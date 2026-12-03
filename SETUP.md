# Setup in Windows / VS Code

Extract ZIP. In the extracted Bushra-profile folder open VS Code terminal (PowerShell). For an empty remote repository:

```powershell
git init -b main
git add .
git commit -m "Build Bushra developer profile"
git remote add origin https://github.com/Bushr-Afridi7/Bushra-profile.git
git push -u origin main
```

If the remote already has commits, clone it first and copy the extracted files into the clone, then commit and push. Never force-push. Authenticate through Git Credential Manager as the owner or authorized collaborator. If Git requests name/email, configure your own Git identity.

On GitHub, open Actions → Refresh developer dashboard → Run workflow. If needed, enable Actions and read/write workflow permissions in repository settings. No personal access token is included or required for the normal workflow. The GraphQL calendar can fail if the token is restricted; the card then shows unavailable data. Statistics are public data and language bytes, not skill levels. The visitor badge is a third-party service and may be unavailable.

To display the README on the main profile, rename the public repository to Bushr-Afridi7 (exact username) or copy the project into a separate public repository with that name. Update the remote URL if renamed.

Local generation: `python scripts/build.py` produces static cards with unavailable live metrics; `python scripts/build.py --live` requests GitHub data. GIFs are already bundled; to regenerate install Pillow and run `python scripts/make_gifs.py`.

Original reference layout is credited; this is a custom recreation, not identical artwork. No reference GIFs were copied. The source artwork license was not confirmed. No real GitHub dashboard or workflow run has been verified from this environment.
