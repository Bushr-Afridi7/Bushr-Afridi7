# Victory Motion Edition (v4)

Copy this update into the existing Git repository, preserving .git. The README uses eight real looping GIFs. The portrait is animated using camera motion, particles and lighting; its original pose is preserved. The developer ID swings. Original third-party character GIFs are not included.

The three data GIFs initially show an unavailable-data state. Run **Refresh developer dashboard** in Actions to populate them with actual GitHub data. The workflow regenerates the GIFs and updates README image version hashes. Data API failures fail the job instead of committing blank charts. The previous commit remains available.

Local regeneration: install Pillow==11.3.0 and CairoSVG==2.8.2 (Cairo system library required). Run `python scripts/build.py --live` with a suitable GitHub token, then `python scripts/motion.py`. Do not commit tokens. Normal setup does not require local Python.
