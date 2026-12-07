repo: Transition-Trails/TTDS
branch: main
path: replit

The design system's own repo. Apps consume it through `replit/tt-tokens.css`,
pulled with `npm run tt:sync` (see `replit/README.md`).

Related repos in the `Transition-Trails` org:

| Repo | What it is |
|---|---|
| `Transition-Trails-Map` | Trail OS monorepo. Replit app "TRAIL OS". Subtree `artifacts/program-map`. Tailwind v4. |
| `TT-Public-Website` | Public marketing site, Vite + React + wouter + Tailwind v4. Replit app "Transition Trails Public Site". Subtree `artifacts/transition-trails`. Copy is data-driven from `src/content/*.json`. |
| `Penny-POC` | Penny proof of concept (private). Being retired into Trail OS in Phase 2. |
| `TT_Salesforce_Devops` | Salesforce DevOps pipeline. |

## Repo layout

As of 2026-11-27 the repo mirrors this project's `project/` tree on `main` (last
merge before this sync: PR #2, program brand assets). The earlier note that the
repo held only a README is out of date.

**Check:** the files above sit at `project/replit/…` in the repo, but
`tt-sync.mjs` reads `replit/tt-tokens.css` from the repo root. Until the script
or the path changes, `npm run tt:sync` may not find the token file.

## Pending sync (not yet pushed)

date: 2026-12-03 · changes made in the design system only; Angela will sync to GitHub later.

- **Trail OS app surfaces and dark theme** (2026-12-07). New `tokens/app.css`; `tt-app-*` color tokens with light and dark values, app type styles, radii and shadow in `tokens.json`; `color-app-*`, `radius-app-*`, `shadow-app` and `text-app-*` utilities appended to `replit/tt-tokens.css`; README section "Product UI: Trail OS app surfaces". Decided by Angela: Trail OS uses the Ridgeline cool neutral, and the app dark theme lives in the design system.
- **Program identities.** New README section and `guidelines/program-identities.md`: shared page grammar from TK-01; each program's signature color, shape, motif, Penny posture, close and code; reuse map; whole-program draft and open questions.
- **Decisions ruled 2026-12-03:** Explorer's Trail joins the Trail Kit family; program codes `FT-`, `GT-W`, `TM-`; badge colors snap to tokens; Sky Blue is shapes only (README Sky Blue rule and `tt-sky-blue` usage in `tokens.json`).
- **Program badges.** `assets/program-brand-assets/` brought into this project from the repo (PR #2), with Explorer's Trail (`#111111` to `#2A2E2C`) and Digital Compass (`#1E4F5C` to `#2F6F7E`) re-exported in every file, and the set README updated. **The repo still holds the old colors for those two sets.**
- **Program looks approved** (2026-12-03): colors, tints, shapes and motifs are the standard.
- **Whole program updated:** Guided Trail and Trail of Mastery do real work on Trail OS; Trail of Mastery also serves Digital Compass clients; Foundations Trail has Platform and Agentforce Foundations editions.
- **Program Stage Colors card** (`guidelines/program-stages.html`) now shows all six program badges with color, shape and motif.
- **Guided Trail weekly kits.** `guidelines/guided-trail-weekly-kits.md`: the 13-week plan, the 16-page weekly kit across five tabs, production steps and open decisions.
- **RESOLVE in every weekly kit.** `guidelines/guided-trail-weekly-kits.md` now maps the seven RESOLVE stages to their evidence sections and kit pages, with a header tracker on every page.
- **Not yet in code:** `tokens/program.css` has no stage classes for Explorer's Trail, Trail Crew or Digital Compass.

## Last sync

date: 2026-11-27
branch: trail-kit-v2 (pull request into main)

- **Trail Kit v2 standard.** Production guideline rewritten for Kit 01 v2:
  per-kit production record, click-through verification, no printed codes
  (Etsy coupons), Explorer's Trail close, Mailinator test data for email kits,
  updated required pages, listing and Penny image standards, delivery and
  support.
- **Kit 01 v2 template.** 21 `TK01-*` pages added to `templates/trail-kit/`
  with a README; `TrailKit.dc.html` marked retired. `kit-record.json` updated to
  v2; new `data/trail-kit-01-test-contacts.csv` and data README.
- **Component notes.** KitCode, CoachNote and the Trail Kit prompt now name
  Penny as the coach voice and say Etsy editions print no code.

## Earlier sync

date: 2026-08-12T00:58:00Z
tree: f2c0fccd4c11 (Transition-Trails-Map) — read-only; no commits made

### Updated in this project

- **Stripped live prices and figures** from the design system. Kit list prices,
  Compass tier amounts and Explorer's Trail tiers now point at the record
  instead of naming numbers. Rule recorded in `readme.md`, `SKILL.md` and
  `replit/replit.md`: never hardcode a price, tier figure, cohort date, seat
  count or coupon code — they live in Trail OS and on the public site.
- **Added a Voice card group** (4 cards): founder voice vs org voice, Angela
  Landrith's profile, and deliberately-empty placeholders for Kim Barnes and
  Hugh Richardson carrying intake questions rather than invented voices.
- **Reconciled Angela's profile with Notion and wrote back.** The
  `my-writing-style` skill carried a funders tone, six core themes and the Oak
  Cliff house metaphor that the Notion page lacked; all three were added to
  Notion, now **v1.1**. Notion remains the source of truth. Detail in
  `guidelines/founder-voices.md`.

### Sync history — 2026-08-06T23:22:00Z

- **Read Trail OS's live token file** and found it fully aligned with this
  system — every shared token matches exactly, including ramps, radii, shadows
  and the focus ring. Only the naming shape differs (`--brand-*` HSL).
- **Adopted the six tokens Trail OS needed and this system lacked**: critical
  100/300/500, slate-mid, shadow-hover, font-mono, plus semantic `danger`,
  `danger-bg`, `danger-border`, `text-muted`.
- Regenerated `replit/tt-tokens.css` (76 tokens) and added a Critical/Danger
  specimen card.
- `guidelines/token-divergence.md` rewritten: what is resolved, what is open.

### Previous sync

- **TTDS repo created and wired up.** `tt-sync.mjs` now defaults to
  `Transition-Trails/TTDS`, reading `replit/tt-tokens.css` from `main`.
- **Nothing pushed yet** — the repo contains only a README. The `replit/` folder
  in this project is the intended contents.
- Read `Transition-Trails-Map` and `TT-Public-Website` to ground the Replit
  starter in the real stack. Both run Tailwind v4 via `@tailwindcss/vite`, which
  removed `presets` — the starter was rewritten around `@theme inline` as a
  result.
- Recorded the three-way token divergence in `guidelines/token-divergence.md`.

## Screen map

| Built here | From these repo files |
|---|---|
| `replit/tt-tokens.css` | Generated from this project's `tokens/*.css`; shape informed by `TT-Public-Website:artifacts/transition-trails/src/styles/tokens.css` and `Transition-Trails-Map:artifacts/program-map/src/index.css` |
| `replit/replit.md` | Repo list and stack facts from both repos' `package.json` |
| `guidelines/token-divergence.md` | `Transition-Trails-Map:artifacts/program-map/src/index.css`, `TT-Public-Website:artifacts/transition-trails/src/styles/{tokens.css,README.md,generate-tokens.js}` |

## Open

- ~~Fraunces~~ **Ruled 2026-08-06: Poppins everywhere, no display face.** The
  public site migrates — but Fraunces is hardcoded as `font-['Fraunces']` in ~90
  places, not driven by the token, so the token change alone is a no-op. Path is
  in `guidelines/token-divergence.md`.
- **Canonical danger red.** Three in use: `#A93F2F` (Trail OS, marked
  "provisional, pending brand book entry"), `#A83A2C` and `#DC2626` (public site).
- **Divergent ramp values.** `green-700`, `amber-100`, `amber-700` differ between
  this system and the public site. Same token names, different hexes.
