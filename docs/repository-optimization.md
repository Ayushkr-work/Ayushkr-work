# Repository Optimization Plan

Audit basis: the 6 public repositories under `Ayushkr-work` as inspected
before this build. Recommendations only — **no repository has been
renamed, deleted, or modified**. Renames in particular require Ayush's
explicit approval, because they change URLs (GitHub redirects old URLs,
but external links and clones should still be checked).

General standards for every featured repository:

- One-line description that states purpose and audience.
- 4–8 relevant topics; no keyword stuffing.
- README from `templates/project-readme.md`: overview, screenshot,
  features, stack, architecture, setup, environment variables, API
  reference where applicable, testing, roadmap.
- `.env.example` with variable names only; real secrets never committed.
  If a secret was ever committed, rotate it — deleting the file later is
  not enough.
- Meaningful commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`,
  `chore:` prefixes with a specific summary.
- Screenshots in `docs/` (compressed, current UI, no personal data).

---

## 1. ScholarERP frontend — `hackstack_scholrerp_proj`

Verified: React 18, React Router, Tailwind CSS, Axios, Recharts,
Framer Motion; `src/` with components, context, pages, utils.
Current README is the default Create React App template.

- **Suggested description:** “ScholarERP frontend — React and Tailwind CSS
  interface for a college ERP covering students, faculty, fees, library,
  placements and more.”
- **Suggested topics:** `react`, `tailwind-css`, `erp`,
  `college-management`, `frontend`, `javascript`
- **README:** Replace the CRA template. Add screenshots of key screens,
  feature list by module, setup (`npm install`, `npm start`), the API base
  URL environment variable, and a link to the backend repository.
- **Architecture:** One diagram or short section: pages → context →
  API service layer → backend REST API. Document auth token storage and
  route protection as actually implemented.
- **Testing:** Testing Library packages are present — state which
  components/flows have tests, or add a small smoke test and say so.
- **Env/security:** Move any hardcoded API URLs/keys to environment
  variables; document them in `.env.example`. Check EmailJS keys are
  public-safe identifiers, not private secrets.
- **Rename suggestion (approval required):** `scholar-erp-frontend`.

## 2. ScholarERP backend — `hackstack_scholrerp_backend`

Verified: Node.js, Express, MySQL (`mysql2`), JWT, bcrypt, Multer,
Nodemailer, Razorpay, Google Generative AI; routes/controllers for
students, faculty, fees, library, placements, results, timetable, leaves,
notices, helpdesk, auth and AI. No README at audit time.

- **Suggested description:** “ScholarERP backend — Node.js and Express REST
  API with MySQL, JWT authentication and role-based modules for college
  administration.”
- **Suggested topics:** `nodejs`, `express`, `mysql`, `rest-api`, `jwt`,
  `backend`, `erp`
- **README:** Create from the template. Include module map, database
  schema overview (tables and relationships, no real data), setup steps,
  seed/demo data instructions if any, and a link to the frontend repo.
- **API documentation:** Table of route groups with method, path, purpose
  and required role; link a Postman collection with example requests and
  no real credentials or tokens.
- **Env/security:** `.env.example` for port, database, JWT secret, mail,
  payment and AI keys (names only). Confirm `.gitignore` covers `.env`,
  uploads, and `node_modules`. Validate inputs (express-validator is
  present), hash passwords (bcrypt is present), and never log secrets.
- **Testing:** Replace the placeholder `npm test` with real tests for auth
  and one or two critical routes, or document manual Postman testing
  honestly until automated tests exist.
- **Folder structure:** Already sensibly layered (config, controllers,
  middleware, routes, services, scripts) — document what each layer owns.
- **Rename suggestion (approval required):** `scholar-erp-backend`.

## 3. `code-submissions`

Verified: Python NeetCode-style submissions, 11 problem folders
(arrays, hashing, two pointers and related patterns), with a README and
the only repository description among the project repos.

- **Suggested description:** “Python solutions to NeetCode data structures
  and algorithms problems, organised by problem with pattern notes.”
  (Refine the current description rather than replacing its meaning.)
- **Suggested topics:** `python`, `data-structures`, `algorithms`,
  `neetcode`, `problem-solving`
- **README:** Index table grouped by pattern (hashing, two pointers,
  sliding window, stack, …) with problem, approach in one line, and
  time/space complexity. State the count accurately and update it as it
  grows; do not inflate it.
- **Quality bar:** Each solution gets a short docstring: approach,
  complexity, edge cases. Add a tiny runnable check or example input/output
  per problem where practical.
- **Growth:** Prefer depth in core patterns over volume. A curated
  “patterns I can explain” section helps interviews more than raw count.

## 4. `tic-tac-toe`

Verified: HTML, CSS and JavaScript (`index.html`, `style.css`, `game.js`,
`options.js`), no README at audit time.

- **Suggested description:** “Browser-based Tic-Tac-Toe game built with
  HTML, CSS and vanilla JavaScript.”
- **Suggested topics:** `javascript`, `html5`, `css3`, `game`,
  `frontend`
- **README:** Screenshot or GIF, how to play, how win/draw detection and
  turn state work, and how to run it (open `index.html` or a static
  server). A live demo via GitHub Pages would strengthen it — enable only
  with Ayush's approval.
- **Polish:** Responsive board, keyboard accessibility, and a reset flow
  are small, credible improvements to document as roadmap items.

## 5. `MyFirst`

Verified: early experiment files, minimal README. Not featured, not pinned.

- **Recommendation:** Leave it as-is, or archive it later with Ayush's
  approval so the profile signals curation. Do not delete it without
  explicit approval, and do not present it as a project.

## 6. Profile repository — `Ayushkr-work`

- Replace the default template README with the profile built in this
  folder, after Ayush's review and approval to push.
- Keep assets, data, scripts, templates and docs organised as in
  `profile-maintenance.md` so the profile stays maintainable.

## Priority order

1. ScholarERP backend README + `.env.example` + API table (biggest gap).
2. ScholarERP frontend README + screenshots (replace CRA template).
3. Repository descriptions and topics for all four featured repos.
4. `code-submissions` pattern index with complexity notes.
5. Tic-Tac-Toe README + screenshot/demo.
6. Optional renames and `MyFirst` archiving — approval required.
