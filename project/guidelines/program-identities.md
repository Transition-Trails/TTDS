# Program identities

Ruled and approved on 2026-12-03 by Angela. Working boards: the "Program identities" page of the Guided Trail Capstone design canvas. Badge files: `assets/program-brand-assets/`.

## The idea

Every Transition Trails program uses the same page grammar, taken from the TK-01 Trail Kit, so all material reads as one family. Each program then takes its own **signature color**, **shape** and **motif** from its badge, so a page can be recognized across a room.

### Shared by every program (never changes)

- Poppins headings, Open Sans body, US English, the brand voice.
- The TK-01 page grid: running header, five edge tabs, main column, side rail.
- Side-rail callouts: Pro tip, Watch out, Remember.
- Penny's panel and her voice: one sentence, then one question.
- Numbered steps with a "You should see" check.
- Your notes lines, footer code and page number.
- Trail Green, Deep Teal and the neutrals as the base palette.

### Owned by each program

| Lever | What it means |
| --- | --- |
| Badge | On the cover, the running header and the footer. |
| Signature color | Leads bands, the active tab and Penny's panel. |
| Shape | The badge outline becomes the tab, step-marker and frame shape. |
| Motif | The badge symbol becomes the divider under titles and the progress marker. |
| Penny's posture | Same voice, different stance per audience. |
| The close | Where the last page sends the reader. |

## The seven

| Program | Family | Signature | Accent | Tint | Ground | Shape | Motif | Penny | Close | Code |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Trail Kits | Trail Kit (retail) | Deep Teal `#2F6F7E` | Clay `#B4552D` | `#F3E7DC` | Kit paper `#FBF7F0` | Printed notebook edge tabs | Ruled lines, dot grid | The kit is the coach; never a human mentor | Explorer's Trail invite, the one Sun Amber button | `TK-<n>-<FEATURE>` |
| Explorer's Trail | Trail Kit (membership; every kit included) | Sky Blue `#7FAFC6` as shapes | Charcoal `#2A2E2C` | `#E3EEF4` | Kit paper `#FBF7F0` | Diamond: markers turned 45° | Winding dashed trail with waypoint dots | Curious | This month's Trail Mission | — |
| Foundations Trail (Platform Foundations; Agentforce Foundations next) | Program, `.is-foundations` | Deep Teal `#2F6F7E` | Sky Blue `#7FAFC6` | `#EDF5F8` | Program doc `#FDFDFC` | Soft rounded square | Stepping stones rising with progress | Plays the staff; patient, one step at a time (proposed; not yet in Penny guidelines) | Mentor sign-off, then the Guided Trail | `FT-<n>` |
| Guided Trail | Program, `.is-guided` | Trail Green `#2F6B3F` | Deep Teal `#2F6F7E` | `#EAF1EC` | Program doc `#FDFDFC` | Shield: tabs and labels end in a point | Signpost arrows marking decisions | Warm and structured | Coach sign-off: Assistant Coach drafts, Coach countersigns | `GT-W<nn>` |
| Trail of Mastery | Program, `.is-mastery` | Charcoal `#2A2E2C` | Trail Green `#2F6B3F` | `#EEEFEE` | Program doc `#FDFDFC` | Hexagon: chamfered corners | Ridge line with a flag at each milestone | Peer-level | Peer review and mentor sign-off | `TM-<n>` |
| Trail Crew | Internal (volunteers) | Charcoal `#2A2E2C` | Trail Green `#2F6B3F` | Warm Gray `#E2E4E1` | `#F1F3F1` | Sewn patch: stitched dashed borders | A row of pines | Coordinator: action-oriented | A Case or board item in Trail OS | — |
| Digital Compass | Partner, `.partner-trail` | Deep Teal `#2F6F7E` | Sky Blue `#7FAFC6` | `#E3EEF4` | Partner sky `#F4F9FB` | Circle: round markers and frames | Compass bearing ticks | Client Liaison: professional, human-gated | The Digital Compass page, the one Sun Amber button | — |

Foundations Trail and Digital Compass both lead with Deep Teal. Tell them apart by ground (program document vs partner sky), shape (rounded square vs circle) and motif.

Trail Crew and Digital Compass rename the five tabs to fit their reader: Crew uses Orient · Prepare · Do · Check · Next Task; Digital Compass uses the nonprofit edition's Why · Decide · Build · Verify · Next Step.

## Decisions (ruled by Angela, 2026-12-03)

1. Explorer's Trail belongs to the Trail Kit family: kit paper and kit page grammar with the Explorer's Trail badge. Clay stays on the kits themselves.
2. Program codes follow the kit numbering rules: `FT-`, `GT-W`, `TM-`; a number is never reused once shipped.
3. Badge colors snap to TTDS tokens: Explorer's Trail `#111111` → Charcoal `#2A2E2C`; Digital Compass needle `#1E4F5C` → Deep Teal `#2F6F7E`. Files re-exported in `assets/program-brand-assets/`.
4. Sky Blue is for shapes only, never text on a light ground (fails 4.5:1). Text on Sky Blue is Charcoal.
5. Trail Crew and Digital Compass are in scope alongside the learner programs.
6. **The program looks are approved:** signature colors, accents, tints, grounds, shapes and motifs in the table above.

## Reuse map: what programs take from the Trail Kit system

**Reuse as is:** the TK-01 page grammar and five-tab spine; the shared inserts (Navigating Setup, Dev Org Setup, Where to Practice, Glossary, Change Record); the standard Penny set and seven Penny beats (Content Topic CT059); one production record per kit or module; Content Item and Product Content Item tracking in Salesforce; the marketing image system (scene, cast, real screen, tag, title); the one-recording engine for social posts.

**Reuse with a swap:**
- Numbering: `TK-<number>-<FEATURE>` becomes `FT-`, `GT-W` and `TM-` with the same rules.
- Marketing image tag: the Deep Teal TRAIL KIT 101 pill takes the program's color and name.
- Start Here and back page become a program welcome page, with no Etsy, license or coupon text.
- Prove it stays, and adds the coach or mentor sign-off.
- The close: Trail Kits point to Explorer's Trail; programs point to their own next step.

**New for each program:** its badge; its color, shape and motif; Penny's posture; a sign-off page (programs only); a coach edition (programs only).

## The whole program

- **Learn on your own:** Trail Kits → Explorer's Trail.
- **Learn with supervision:** Foundations Trail → Guided Trail → Trail of Mastery.
- **Where the work is real:** Trail OS and Digital Compass clients.

Foundations Trail has two editions: Salesforce Platform Foundations (now) and Agentforce Foundations (next). Learners work solo in a seeded practice org, with Penny playing the staff.

| Program | Practice | Real work on Trail OS | Real nonprofit clients (Digital Compass) |
| --- | --- | --- | --- |
| Foundations Trail | Solo practice org; Penny plays the staff | — | — |
| Guided Trail | Trailhead Pantry Dallas capstone | A Trail OS story every week | — |
| Trail of Mastery | Role trail projects | Yes, like the Trail Crew | Yes: supervised client projects |
| Trail Crew | — | Builds and tests Trail OS | — |

Trail of Mastery is the Trail Crew plus real clients.

Open questions:
- Is Foundations → Guided → Mastery the path learners should see?
- Do Explorer's Trail members move into Foundations, or can they join any supervised trail?
- Foundations codes: one `FT-` series with Platform and Agentforce editions, or two series?
- Does a learner need Platform Foundations before Agentforce Foundations?

## Still open

- Trail Kits needs its own mark: badge, symbol and Slack emoji.
- Program dividers (motif SVGs) and program tag pills for marketing images, now that the looks are approved.
- Foundations Trail Penny posture is still a proposal until it is added to the Penny guidelines.
