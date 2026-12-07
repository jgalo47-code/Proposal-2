# Dashboard Guide

Open `index.html` in any modern browser. No internet or server is required.

## Reading the dashboard

- **Filters (top):** choose a program and/or year level. All cards and charts update; the header shows how many of the 40 responses are included.
- **Summary cards:** number of responses, share of students who attended no trainings, and the most common skill, interest, and wanted workshop for the current filter.
- **Bar charts:** each bar shows a count and the percentage of respondents. For the self-rating chart, the bar is the average on a 1 to 5 scale.

## Charts

| Chart | Question | What it tells you |
|---|---|---|
| Respondents by program / year level | A1, A2 | Who answered the survey. |
| Skills students have | B1 | The talent already available on campus. |
| Areas of interest | C1 | What students want to learn or do more of. |
| Average self-rating | E1 | How students rate technical, communication, leadership, and creative skills. |
| Trainings attended | D1 | Past participation in trainings. |
| Training topics attended | D2 | Which topics students have already covered. |
| Activities joined | F1 | Current student involvement. |
| Workshops students want | G1 | Demand for new trainings, useful for planning. |

## Headline findings (all 40 responses)

- 16 of 40 students (40%) have attended no trainings, seminars, or workshops since enrolling.
- Most common skills: video or photo editing and public speaking or hosting (14 each).
- Top interest: community service (21), followed by media and communication (19).
- Most requested workshops: career readiness (30), music, dance, and performing arts (27), leadership and team management (26).
- Respondents are mostly from BS Information System (12), BS Education (8), and BS Information Technology (7), and mostly 3rd and 4th year (13 each), so results lean toward those groups.

## Changing the dashboard

- **Layout, colors, charts:** edit `template.html`, then run `python build_dashboard.py` to regenerate `index.html`. Do not edit `index.html` directly, because it is overwritten on each build.
- **Add a chart:** add a `<div class="card">` with an empty `<div id="myid">` in `template.html`, then call `bars('myid', tally(rs,'field'), n, pct)` inside `render()`.
- **Refresh data:** see `docs/data-dictionary.md` for the expected columns, then replace `data/survey.xlsx` and rebuild.
