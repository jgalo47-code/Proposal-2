# GitHub Upload Guide

## 1. Create the repository

1. Sign in at https://github.com and click **New repository**.
2. Name it `student-talent-dashboard`. Choose **Private** if the data should not be public, or **Public** if you want to share it (see `docs/data-privacy.md`).
3. Click **Create repository**.

## 2. Upload the files

**Web (easiest):**
1. On the new repository page, click **uploading an existing file**.
2. Drag in everything from the unzipped project: `index.html`, `build_dashboard.py`, `template.html`, `README.md`, `.gitignore`, and the `data` and `docs` folders.
3. Add a commit message such as "Add student talent dashboard" and click **Commit changes**.

**Command line:**
```bash
cd student-talent-dashboard
git init
git add .
git commit -m "Add student talent dashboard"
git branch -M main
git remote add origin https://github.com/<your-username>/student-talent-dashboard.git
git push -u origin main
```

## 3. Publish as a website (optional)

1. Open **Settings > Pages**.
2. Under **Build and deployment**, select **Deploy from a branch**, branch `main`, folder `/ (root)`, then **Save**.
3. After about a minute, the dashboard is at `https://<your-username>.github.io/student-talent-dashboard/`.

Note: GitHub Pages on a free account requires a public repository. Everything in a public repository is visible to anyone, so check `docs/data-privacy.md` first.

## 4. Update later

1. Replace `data/survey.xlsx`.
2. Run `python build_dashboard.py`.
3. Upload or `git commit` and `git push` the changed `index.html` and `data/survey.xlsx`.

## Troubleshooting

- **Page is blank locally:** open `index.html` in a desktop browser. Some phone file viewers block scripts; use the GitHub Pages link instead.
- **`ModuleNotFoundError: pandas` or `openpyxl`:** run `pip install pandas openpyxl`.
- **Pages shows 404:** wait a minute, then confirm the branch and `/ (root)` folder in Settings > Pages and that `index.html` is in the repository root.
