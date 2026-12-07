# Student Skills and Talent Repository Dashboard

An interactive, single-page dashboard built from the *Student Skills and Talent Survey* (40 responses). It shows what skills students have, what they want to learn, which trainings they have attended, and which workshops the university should offer. Filter by program and year level.

## Repository structure

```
student-talent-dashboard/
├── index.html            # the dashboard (open in any browser, no server needed)
├── build_dashboard.py    # reads data/survey.xlsx and regenerates index.html
├── template.html         # dashboard layout and charts
├── data/survey.xlsx      # raw survey export
├── docs/
│   ├── dashboard-guide.md      # how to read and change the dashboard
│   ├── data-dictionary.md      # every survey column and how it is processed
│   ├── github-upload-guide.md  # step-by-step upload and GitHub Pages
│   └── data-privacy.md         # privacy notes before sharing
└── README.md
```

## Documentation

- [Dashboard guide](docs/dashboard-guide.md)
- [Data dictionary](docs/data-dictionary.md)
- [GitHub upload guide](docs/github-upload-guide.md)
- [Data and privacy notes](docs/data-privacy.md)

## View it locally

Double-click `index.html`. It works offline because the data is embedded in the page.

## Update the data

1. Replace `data/survey.xlsx` with the new Google Forms export (keep the same columns).
2. Run:
   ```bash
   pip install pandas openpyxl
   python build_dashboard.py
   ```
3. Commit and push the updated `index.html` and `data/survey.xlsx`.

## Upload to GitHub

**Option A: web upload (no tools needed)**
1. Sign in at github.com and click **New repository**. Name it `student-talent-dashboard`, then **Create repository**.
2. Click **uploading an existing file**, drag in all files and the `data` folder, then **Commit changes**.

**Option B: command line**
```bash
cd student-talent-dashboard
git init
git add .
git commit -m "Add student talent dashboard"
git branch -M main
git remote add origin https://github.com/<your-username>/student-talent-dashboard.git
git push -u origin main
```

## Publish it as a website (GitHub Pages)

1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then **Save**.
3. After a minute the dashboard is live at `https://<your-username>.github.io/student-talent-dashboard/`.

## Data and privacy notes

- Respondents consented to participate (18+ agreement). The dashboard keeps no timestamps or names, only answers.
- `data/survey.xlsx` is the raw export. If the repository will be public, check that it contains no personal information (or remove it and keep only `index.html`).
- The odd `E1 … [Area]` column in the export (a stray form row) is ignored.
- Program names are cleaned for consistent capitalization (for example `BS BIOLOGY ` becomes `BS Biology`). Answers such as "BSCE" and "BS Information System" are kept as separate programs.
