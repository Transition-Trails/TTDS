repo: Transition-Trails/TTDS
branch: main
path: project/replit

The design system's own repo. `main` mirrors this project's `project/` tree.
Apps consume it through `project/replit/tt-tokens.css`, pulled with
`npm run tt:sync` (see `replit/README.md`).

Related repos in the `Transition-Trails` org:

| Repo | What it is |
|---|---|
| `Transition-Trails-Map` | Trail OS monorepo. Replit app "TRAIL OS". Subtree `artifacts/program-map`. Tailwind v4. Installs this system through `src/styles/tt-tokens.css` and its own `tt:sync` and `tt:check` scripts. |
| `TT-Public-Website` | Public marketing site, Vite + React + wouter + Tailwind v4. Replit app "Transition Trails Public Site". Subtree `artifacts/transition-trails`. Copy is data-driven from `src/content/*.json`. |
| `TT_Salesforce_Devops` | Salesforce DevOps pipeline. |

## Pending sync

- **Trail OS app surfaces and dark theme** (PR #4): `tokens/app.css`, `tt-app-*` tokens with light and dark values, app type at a 16px body, app radii and shadow, `color-app-*` and related utilities in `replit/tt-tokens.css`, README section "Product UI: Trail OS app surfaces".
- **Clean-up, 2026-12-07:** Trailhead exception for Salesforce's training site; change chain is now Case, Change Request, Stories, Sprint, Release (Features and Epics removed); Trail OS surfaces brought up to date; outdated token reconciliation notes moved to `archived/guidelines/`; starter `tt-sync` reads `project/replit/tt-tokens.css`; starter `tt-check` no longer flags Trailhead or Trailblazer.

## Open

- **Program badge files in the repo** still carry the old Explorer's Trail (`#111111`) and Digital Compass (`#1E4F5C`) colors. This project's files are updated; the repo copies need replacing.
- **`tokens/program.css`** has no stage classes for Explorer's Trail, Trail Crew or Digital Compass.
