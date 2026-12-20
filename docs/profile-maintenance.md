# Profile Maintenance Guide

This profile is designed to be updated in minutes. Nothing here requires
redesigning the README to add a project, a skill, or a link.

## Still to confirm (Ayush)

- [ ] Is **“ScholarERP”** the correct public name for the
  `hackstack_scholrerp_proj` + `hackstack_scholrerp_backend` project?
  The featured description only claims modules and dependencies verified in
  the repositories. Confirm the one-line purpose and audience before pushing.
- [ ] LinkedIn URL (not added — none was provided).
- [ ] Portfolio website URL (not added — none was provided).
- [ ] Coding-profile URL (LeetCode / NeetCode / Codeforces) if you want one shown.
- [ ] ScholarERP live-demo URL and screenshots, if available.

## Repository layout

```text
README.md                              Profile page (generated section between markers)
assets/banner.svg                      Custom banner
data/featured-projects.json            Manually controlled featured list
scripts/update_featured_projects.py    Regenerates the featured section
templates/project-readme.md            Reusable README template for new projects
docs/profile-maintenance.md            This guide
docs/repository-optimization.md        Per-repository improvement plan
.github/workflows/                     Optional automation
preview.html                           Local preview (not needed on GitHub)
```

## Update featured projects

1. Edit `data/featured-projects.json` — add, remove, or reorder entries.
   Keep 3–6 strong projects. Each entry needs `name`, `description`,
   `stack`, and `links` (label + url; add `repo` as `owner/name` to enable
   optional GitHub metadata fetching).
2. Regenerate the README section:

   ```bash
   python3 scripts/update_featured_projects.py          # offline, JSON only
   python3 scripts/update_featured_projects.py --fetch  # also try GitHub API
   python3 scripts/update_featured_projects.py --check  # verify, write nothing
   ```

3. Never edit between `<!-- FEATURED:START -->` and `<!-- FEATURED:END -->`
   by hand — the script owns that block.

## Enable the optional GitHub Action

The workflow in `.github/workflows/update-featured-projects.yml` runs on
manual dispatch and weekly. It regenerates the featured section with
`--fetch` and commits only if `README.md` changed. It needs no secrets;
the built-in `GITHUB_TOKEN` with `contents: write` is enough. To disable
automation, delete or rename that file — manual script runs still work.

## Update skills

- Edit the text lists in `README.md` first; text is the source of truth and
  works in light and dark mode.
- Icons come from skillicons.dev, e.g.
  `https://skillicons.dev/icons?i=python,js,react&theme=dark`.
  Keep one row per category, height `36`, and meaningful `alt` text.
  Skills without a reliable icon (SQL, Gemini API, LangGraph, CS
  fundamentals) stay as text — do not substitute a misleading logo.
- Keep “Currently Exploring” separate from established skills.

## Update the banner

Edit `assets/banner.svg` directly (plain SVG, generic font stack, no
external assets or animation). Keep the 1200×360 viewBox, dark navy /
charcoal palette, and subtle cyan accent. Check text fits at mobile width:
the name and title must remain legible when scaled down.

## Analytics widgets

Stats, top languages, and streak cards are third-party images keyed to
`Ayushkr-work` and themed to match the banner. They show live GitHub data
only — no manual numbers to maintain. If a widget service is down, the
`alt` text still reads sensibly; remove a card rather than replacing it
with a static claim.

## Add a new project (checklist)

1. Create the repository with a clear name and one-line description.
2. Copy `templates/project-readme.md`, fill every section honestly, add a
   screenshot, `.env.example`, and run/test instructions.
3. Add relevant repository topics (see `repository-optimization.md`).
4. If it is among your strongest work, add it to
   `data/featured-projects.json`, rerun the script, and consider pinning it
   (GitHub allows up to 6 pinned repositories).
5. Remove or demote a weaker featured project to keep the section focused.

## Recommended pinned repositories

1. `hackstack_scholrerp_proj` — ScholarERP frontend
2. `hackstack_scholrerp_backend` — ScholarERP backend
3. `code-submissions` — Python DSA practice
4. `tic-tac-toe` — frontend fundamentals

Do not pin `MyFirst` or the profile repository itself.

## Manual GitHub profile fields

These cannot be set from this repository; set them in
GitHub → Settings → Public profile:

- **Name:** Ayush Kumar
- **Bio:** see options below
- **Location:** Odisha, India
- **Public email:** work.ayushkr@gmail.com (only if you want it public;
  it is already in the README at your instruction)
- **Website / social accounts:** add only real, verified links

### Bio options (each ≤160 characters)

1. **Recommended:** `Aspiring Software Engineer | Python · React · Node.js | Building full-stack & AI-powered applications | B.Tech CSE '27`
2. `CS undergrad building full-stack apps & REST APIs with Python, React and Node.js. Exploring data engineering and AI.`
3. `Aspiring Software Engineer from Odisha, India. Full-stack & backend development, DSA in Python, AI-powered apps.`

## Ground rules

- No fabricated skills, projects, achievements, or links.
- No skill percentages or progress bars.
- Keep learning interests in “Currently Exploring”, not in Technical Skills.
- Prefer one strong, documented project over several thin ones.
