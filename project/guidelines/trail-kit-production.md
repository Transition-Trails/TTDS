# Trail Kit production — system-driven from Trail OS

Every Trail Kit is a **Product2 record in Trail OS (Salesforce)** with its content assets as related records. The printed PDF is an *output* of that record, not a hand-built document. Kit 02 should cost a data entry session plus a layout pass — not a rebuild.

`templates/trail-kit/kit-record.json` is the Kit 01 v2 record and doubles as the schema example. It is prototyped here until the Trail OS records exist; after that it is exported, not hand-edited.

---

## Why the record is the source of truth

Every recurring defect in Kit 01 came from the same root cause: **the same fact written in more than one place.** The coupon code lived in a component and again in inline markup. Page numbers were hand-typed on 13 pages. A URL appeared in a QR code and again in a resource row. Fix one, miss the other.

The record removes the duplication at its source. If a value appears in the printed kit more than once, it belongs in the record and gets read from there — not retyped.

**What stays hand-written:** the prose. Explanations, coach notes, the "why this matters" copy. That writing is the product — it needs a person's judgment, it must stay click-editable in the design editor, and it must paint instantly when the page streams. Do **not** convert body copy into template holes.

**What comes from the record:** identifiers, counts, URLs, coupon codes, step titles and their verify lines, resource rows, troubleshooting rows, decision prompts, screenshot slot ids. Anything that must agree with itself across pages, or that changes per kit while the layout stays fixed.

---

## Object model

### `Product2` (standard) — one per kit
The kit itself. Uses standard fields so it prices, sells, and reports like any other product.

| Field | Purpose |
|---|---|
| `Name`, `ProductCode` | `Trail Kit 01 — Einstein Activity Capture`, `TK-01` |
| `Family` | Always `Trail Kit` — separates kits from program enrollments |
| `Trail_Kit_Number__c` | The number printed on every page header |
| `Feature_Area__c` | The Salesforce feature the kit covers |
| `Version__c`, `Published_Date__c` | Print these on the back cover so support knows which edition someone holds |
| `Time_Estimate_Minutes__c`, `Difficulty__c` | The cover's expectation-setting stats |
| `Requires_Credential__c` | `None` for every kit — kits never require a certification |
| `Next_Kit_Code__c` | Drives the "your next trail" cross-sell |
| `Landing_URL__c`, `Etsy_URL__c`, `Compass_URL__c` | Every TT-owned QR target |

### `Trail_Kit_Edition__c` — child, one per audience
Two per kit: **Learner** and **Nonprofit**. Same feature, different reasoning and different framing. Carries the tab labels, page count, and that edition's coupon (an Etsy coupon for Etsy editions; never printed in the kit). `Includes_Affiliate_Links__c` is the switch that keeps affiliate rows out of the nonprofit edition.

### `Trail_Kit_Step__c` — child, the Build tab
One record per step, with `Editions__c` controlling which editions include it (the nonprofit edition runs 5 steps, the learner edition 7). `Verify_Text__c` is required — **no step ships without an observable outcome.** `Screenshot_Slot_Id__c` maps to the `<image-slot id>` in the document, which is how a screenshot survives a re-layout.

### `Trail_Kit_Asset__c` — child, the content inventory
Every video, audio segment, template, and resource link. `Type__c` is `Video | Audio | Template | Resource Link | Screenshot`. `Is_Affiliate__c` drives the affiliate badge **and** the disclosure block — if any included asset is affiliate, the disclosure must print. That relationship should be enforced, not remembered.

### `Trail_Kit_Decision__c` and `Trail_Kit_Issue__c` — children
The Decide tab's prompts, and the troubleshooting table's symptom / likely cause / fix rows. Both ordered by `Sort_Order__c`.

---

## The production record

Every kit has one **production record**: a Claude Doc named `Trail Kit nn Production Record: <Feature>`, copied from the previous kit's record. It holds the Product2 fields, editions, steps with verify lines and slot ids, decisions, issues, assets, QR destinations, the Etsy listing, the screenshot log, the practice-org change log, open differences from this guideline, and the pre-print checklist. Open items are checkboxes so whoever builds them (ChatGPT for images and creative work, Claude for pages and org work) can pick them up from the Notion build queue. Kit 01's record is the worked example: [Trail Kit 01 Production Record](https://claude.ai/artifact/JQc8h5qf3HFjac376LcvDT).

The record is filled first and entered into Trail OS from there. When the record and the pages disagree, the record wins and the page is fixed.

## Producing a new kit

0. **Copy the production record** and fill what you know before any page is drafted.
1. **Clone the Product2 record** in Trail OS, set number, feature area, and time estimate.
2. **Enter the children** — steps with verify lines, assets, decisions, issues. This is the actual authoring work and it happens in Salesforce, where it is reportable and reviewable.
3. **Export the record graph** to `kit-record.json`.
4. **Copy the `TK01-*` pages in `templates/trail-kit/`** (the v2 template; see its README) to a new folder, renumber every identifier, and fill the layout from the record. The nonprofit edition still starts from `trail-kit-nonprofit/` until it is rebuilt to v2.
5. **Click through every step in a practice org first.** No menu path, button label or "you should see" line is written from memory or from documentation alone. Capture a screenshot of each screen, number it in the kit's `Build screenshots` folder, and log it in the production record.
5a. **Walkthrough before voices.** Run the whole kit start to finish in a fresh practice org and screen-record it, one clip per section (test data, Build 1-5, 6-11, 12-16, Test). Correct the pages and scripts to match the screens. Only then record Penny's narration. A segment covering a step that hasn't been walked through on film waits. When a later fix changes a recorded line, change the voice node's text in the same step as re-recording it.
6. **Write the prose.** The record gives you the skeleton; the voice is still yours. Check every page's fit with the real fonts (Poppins, Open Sans) loaded, never fallbacks: content must clear the footer.
7. **Run the pre-print checklist** below.
8. **Attach the finished PDF** back to the Product2 record as a ContentVersion, tagged with `Version__c`.

## Bound editions — the sellable PDF

`templates/trail-kit-bound-learner/` and `templates/trail-kit-bound-nonprofit/` are the **assembled deliverables**: the full kit plus all six inserts in one document, one file per audience.

| Edition | Pages | License variant |
|---|---|---|
| Learner | Kit 01 v2: 20 kit pages + inserts | Individual |
| Nonprofit | 21 (15 kit + 6 inserts) | Nonprofit organization |

Assembly rewrites each insert's eyebrow line for a bound context — a loose sheet says "Read this before Tab 3", the bound version says "Decide this before Tab 3, page 5" with the real page number. Never bind a sheet with its loose-hand-out copy intact.

**These are generated, not hand-edited.** They are assembled from `templates/trail-kit*/` and the six insert templates. Edit the source, then regenerate — a fix applied only to a bound file is lost on the next build, and a fix applied only to a source will not appear in the PDF already on sale.

The bound contents page carries two link columns: the kit's tabs and the six inserts. Every row is an internal anchor, so the PDF's table of contents is tappable.

### Exporting

Export to PDF from the bound file. Both stay useful in two places at once:

- **Printed.** Letter, one section per sheet. The fill-in sheets (change record, note pages, verification log) are why people print it.
- **GoodNotes / annotation apps.** Internal anchors and external links survive the PDF, so a reader on an iPad taps a contents row to jump and taps a QR block to open the video. The screenshot slots and ruled areas are where they write.

Because both audiences annotate, never place content where a reader is meant to write, and never rely on a QR alone — every code sits beside a label and a caption that say what it opens.

## QR codes

`QRLink` prints a short line under the label showing **where the code goes** — the host only (`transitiontrails.org`), single-line with an ellipsis fallback. It does not print the full path: a path needs ~132px against the ~115px text column of a 2in rail, so it wrapped and stranded characters mid-word. The QR itself carries the real URL.

That means **the caption has to do the explaining — never repeat the URL in it.** A caption restating the href shows the reader the same string twice.

Good: "16 min walkthrough" · "Free, permanent, no credit card." · "Print more, free." · "Scan for current exam format and fee."
Bad: "transitiontrails.org/kits/license" · "developer.salesforce.com/signup"

For anything whose figures change (exam fees, storage limits, pricing), point at the code rather than printing the number, and say so in the caption.

## Kit numbering

**Numbers read like a course catalog: the hundreds digit names the collection.** Ruled by Angela, 2026-12-03, replacing the single 01, 02, 03… sequence, because the catalog is growing past 30 kits (Sales Cloud and Service Cloud kits for certification study).

| Number | Collection |
|---|---|
| `00` | Front door: Kit 00, the portfolio site every other kit adds to |
| `1xx` | Platform Admin, the foundation and the prerequisite for both consultant exams |
| `2xx` | Sales Cloud (lines up with exam Sales-Con-201) |
| `3xx` | Service Cloud (lines up with exam Service-Con-201) |
| `4xx` | Experience Cloud (reserved) |
| `5xx` | AI and Agentforce |

Inside a hundred, numbers go in ship order with no gaps; the gaps between hundreds are the design, not missing kits. Pick a kit's hundred before production starts. After the 2026-12-03 one-time change, a kit never changes number once it ships.

The one-time change: Kits 01–11 became 101–111 (`TK-01-EAC` → `TK-101-EAC`) Kit 12 became 501 (`TK-12-AGENT` → `TK-501-AGENT`), and the AIforce Foundations kits 13–16 became 502–505 in exam-weight order (502 Bring Your CRM Into Any AI Tool, 503 Write AI Skills That Work, 504 Work With Agents in Slack, 505 Your AI Coworker, Set Up Safely); together they are the Agentforce Pass (`TK-PASS-500`). Kit 00 keeps 00. Resources that are not kits keep their own codes (`TK-27-ADM`, the 2027 Admin Trail Planner). Kit 01 is live: it keeps its Etsy listing and kit page and switches title, files and slug at v1.1. Product2 updates: Case 00001345.

Product code is `TK-<number>-<FEATURE>`, plus `-NP` for the nonprofit edition: `TK-101-EAC` and `TK-101-EAC-NP` are the two editions of one kit, not two kits. Both editions share the kit number always. Wherever this guideline writes `NN` or `nn` (`tk-NN`, `Trail Kit NN`, `TK-NN-ABBR`), read the kit's full number: `tk-101`, `Trail Kit 101`, `TK-101-EAC`.

Every identifier inside a kit carries the number too — `image-slot` ids (`kit101-shot-step1`, `kit101np-cover-front`; Kit 01's v1.0 pages still use `kit01-`), coupon codes, and URLs. When cloning a kit, renumber all of them; a stale id is invisible in print but collides with the kit it was copied from, so two kits would share dropped screenshots.

**Collections and certifications.** A kit belongs to one named **collection** (the first covers the standard features of a sales or service org; later ones cover areas such as Experience Cloud) and can map to one or more **Salesforce certifications** it prepares the buyer for. The collection matches the kit's hundred; certifications stay a multi-select on the kit's Product2 record, so one kit can support more than one exam (103 Duplicates supports Platform Administrator and the Sales exam's Data Management section). The store groups kits by collection and filters by certification, so a certification path is a filter across collections, not a separate numbering.

Do not skip numbers inside a hundred to imply a bigger catalog. Kit 201 shipping alone is honest; Kit 207 shipping alone tells a buyer six things are missing.

## Shared inserts

Some pages are not kit-specific. Author them **once** under `templates/` and include the same sheet in every kit that needs it — never copy the markup into a kit and edit it there.

| Insert | Template | Notes |
|---|---|---|
| Permitted Use | `templates/license/` | **Required in every kit.** Set `edition` to `individual` or `organization`. |
| Salesforce Glossary | `templates/glossary/` | Twenty terms the kits use without defining. |
| Navigating Setup | `templates/setup-navigation/` | Every kit that says "type this into Quick Find" — so, all of them. |
| Where to Practice | `templates/where-to-practice/` | Decide before setting anything up; ships with the dev-org sheet. |
| Sandboxes | `templates/sandboxes/` | Any kit whose feature would be built in a real org. Reference, not a build-along — Developer Edition has no sandbox. |
| Security Model | `templates/security-model/` | Any kit touching users, access, or "why can this person not…". |
| Report Types | `templates/report-types/` | Any kit that produces or depends on a report. The adoption lever behind all reporting. |
| Dev Org Setup | `templates/dev-org-setup/` | Every kit that expects a practice org. |
| Change Record | `templates/change-record/` | Fill-in sheet; buyers photocopy it. |

Bind them behind the tabs in this order: **Permitted Use · Glossary · Navigating Setup · Where to Practice · Dev Org Setup · Change Record.** Where to Practice comes *before* Dev Org Setup deliberately — it exists to stop someone setting up a developer org that cannot host the feature, so it cannot sit after the sheet it is meant to gate. Three carry weight beyond their page count:

- **Permitted Use** is the one page a paid product cannot ship without. The learner edition licenses to one person; the nonprofit edition licenses organization-wide *after we verify nonprofit status*. Never ship a kit with the wrong variant.
- **Where to Practice** exists because the dev-org sheet alone is misleading: several features our kits cover are absent from Developer Edition, and a reader who follows only that sheet concludes they did something wrong. The two ship together.
- **Change Record** is the programs' central discipline reduced to one page. It is also the cheapest thing in the kit and the most cited back to us.

When Salesforce changes a limit or renames a menu, these files change once — not once per kit.

## The product companion

A Trail Kit is a **Product2 record with a companion set of content**, not a PDF with extras. The kit is not shippable until all of these exist and are linked to the product:

| Companion asset | Note |
|---|---|
| Kit PDF | Generated from the template. Never hand-edited. |
| Build With Me video | Chaptered to match the numbered build steps exactly. |
| **Test data CSVs** | Required on every kit. Delivered on the kit page, behind the access code. |
| Start Here PDF | One of the two files Etsy delivers, with the full kit PDF: access code, kit page link and QR, what to do first, where to get help. Template: `Trail-Kit-Start-Here-Template.docx`. |
| Penny's "Explain it in 90 seconds" video | Penny models the 90-second portfolio story; QR on the Prove it page. |
| Landing page | Every QR destination resolves from a field on the kit’s Product2 record — see below. |
| Shared inserts | Referenced from `templates/`, never copied into the kit. |
| Referral link | On the back cover of every kit, and the reason the permitted-use sheet can say "share your link, not the file". No printed codes. |

### QR destinations come from the product record

**No QR URL is typed into a template.** Each one resolves from a custom URL field on the standard **Product2** record for that kit — `Build_Video_URL__c`, `Test_Data_URL__c`, `Kit_Landing_URL__c`, `Programs_URL__c`, `Compass_URL__c`, `Certification_URL__c`, `Audio_URL__c`, `Penny_Video_URL__c`.

Every kit-owned code points to the **code-gated kit page** (`transitiontrails.org/kits/tk-nn`), never straight to a file, so a link can be fixed without reprinting and a buyer without the code sees the sales page.

Two consequences worth stating plainly:

- **Assembly fails rather than ships when a required field is blank.** A dead QR in a printed notebook is worse than no QR at all — the reader cannot tell whether the link is broken or they scanned it wrong, and there is no way to fix a printed page.
- **A URL change is a record edit, not a reprint of the source.** Move the video, change the Drive folder, rename a landing page, and the next generated PDF picks it up. This is the whole reason kits live in Salesforce rather than as loose files.

Destinations we do not own — Salesforce help articles, credential pages — stay literal in the template, since there is no record field that should govern them.

### Test data is required on every kit

**No kit ships without CSVs.** This is a product principle, not a checklist item: we remove the difficulty of getting started so the buyer spends their time building the skill rather than inventing records. A kit that assumes the reader already has usable data has quietly handed back the hardest part of learning alone — and that part is precisely what our coaching exists to absorb.

The practical test: could someone with an empty practice org complete every exercise using only what came in the download? If not, the data set is incomplete.

### Test data is designed, not dumped

Build the CSVs so the kit's own teaching points are demonstrable. Tidy data teaches nothing. Kit 02's set deliberately contains:

- **Accounts with no related records** — without these, the *with or without* join is an abstraction and the reader never sees rows disappear.
- **A near-duplicate pair** — the reason a total is quietly one too high.
- **Scattered blank fields** — where people first learn that a filter treats blank differently from zero.
- **Spread across months and owners** — so grouping and summarizing produce something worth reading.

**Addresses.** If the kit's feature sends, receives or captures email (Kit 01, Einstein Activity Capture), the test data must use addresses that can really receive mail: public **Mailinator** inboxes (`trailkit01avery@mailinator.com`), with a step telling the buyer to swap `trailkit01` for a word only they would use, because Mailinator inboxes are public. Every other kit uses `.example.com` / `.example.org` so nothing can receive mail. Either way, say in the README how to filter the data back out (by `@mailinator.com` or `.example.com`).

**Names.** Test records never use a prohibited term (Trailhead, Trailblazer, Ohana, Ranger, Expedition). Kit 01's "Avery Trailhead" was renamed Avery Ridge for this reason.

## Required pages

Every kit, both editions, ships with these. An edition may add pages but must not drop one:

**Front cover · Before you start (with contents and video index) · Tab 2 Prepare · Test data · Tab 3 Build · Tab 4 Verify: test script · When it doesn't work · How to turn this off · Prove it · Go-live checklist · Reflection · Resources · Tab 5 Next: Explorer's Trail · Back cover (About Transition Trails)**

A Certifications page is optional: add it only when the kit's feature maps to a certification exam objective. Kits never require a certification.

Three of these are the reason a kit is worth paying for rather than reading free documentation:

- **When it doesn't work** — the failure modes, with cause and fix. Free docs describe the happy path; this is what people actually pay for.
- **How to turn this off** — a rollback page. Nobody else includes one, and it is what makes a nervous buyer willing to try something on a live org.
- **Video index** — chaptered, with runtimes. The videos are a large part of the price; without an index the buyer cannot see what they bought.

The learner edition additionally carries a career page ("why this makes you employable"), note lines on every page, and closes on Explorer's Trail. Affiliate links are optional per kit, only where one truly fits; Kit 01 has none. The nonprofit edition never carries affiliate links and closes on Digital Compass.

## Pre-print checklist

- [ ] Every identifier in the document matches the record — kit number, product code, every URL.
- [ ] Page numbers in footers match the contents page. Re-check after *any* page insert.
- [ ] Every step has a verify line and a screenshot slot with a unique id.
- [ ] Affiliate rows present ⇒ disclosure block present. Nonprofit edition ⇒ neither.
- [ ] Every TT-owned URL resolves. A QR to a 404 is worse than no QR.
- [ ] No page overflows its print box; no content collides with a footer.
- [ ] All thirteen required pages present.
- [ ] Contents page numbers match the footers. Footers are derived from document order — never hand-typed.
- [ ] US English throughout — sweep for *licence, authorised, summarised, organisation, behaviour, recognise, analyse, practise, centre, colour*. "license" is both noun and verb; this has regressed twice.
- [ ] Mono/code strings carry `white-space: nowrap` so they cannot break across lines.
- [ ] Every menu path and "you should see" line was clicked through in a practice org and has a screenshot in the record's log.
- [ ] Salesforce Help titles copied from the Help table of contents, not from memory.
- [ ] No live prices and no coupon codes printed in the kit.
- [ ] Prohibited terms swept, test data included: Trailhead (except naming Trailhead Playground), Trailblazer (except Trailblazer Community), Ohana, Ranger, Expedition.
- [ ] Penny: one sentence, then one question; labeled "Penny, your trail guide"; never interactive; no program benefits in the kit.
- [ ] Sun Amber used once per kit, on the closing call to action.
- [ ] Content Item records created for the kit and its Etsy listing, each linked to the edition's Product2 (see Salesforce launch records).

## Listing and media standard

Every kit's Etsy listing has a title of at most 140 characters, a description, and 13 tags of at most 20 characters each. Set the price in Etsy, never in the description, so the founding price can change without an edit. End the description with "Transition Trails is not affiliated with or endorsed by Salesforce."

**Listing photos show the real kit.** They're built from the rendered kit pages, not generated scenes, so a buyer sees exactly what they get. Seven Etsy photos, **2667 x 2000 pixels, 4:3 landscape, JPG**, named `tk-NN_etsy-NN-<what>.jpg`, uploaded in this order: cover · what's inside (every page) · Plan, Build, Test, Prove · Build · read it, watch it, listen along (the extras) · who it's for · mission. Cream ground, Poppins headlines with one Clay accent phrase, short bullets, page mockups with a soft shadow, the Trail Green edge band and the footer line `TRANSITION TRAILS · TRAIL KIT NN · <FEATURE>`. Penny and the trail scene stills from the standard set are the only illustrations.

- **The cover must survive Etsy's crops.** Etsy shows the first photo as a square, and narrower still on phones, so the kit cover and its title sit inside the middle 60% of the width. Check the square and portrait crops before uploading.
- **Never show the Start Here page or anything with an access code** in any photo or video.
- **Listing video:** 5 to 15 seconds, 1440 x 1080, H.264, no sound (Etsy plays it muted), a slow-zoom slideshow of the listing photos with short crossfades. It's placed second, right after the cover.
- **Website store photos** use the same pages and layout at 2400 x 1800 webp, named `tk-NN_store-NN-<what>.webp`, nine in this order: cover · what's inside · plan · build · test · prove · extras · who it's for · mission. Each one has alt text under about 110 characters, kept in `tk-NN_store-alt-text.json`.
- Kit 01's sets are the reference: Drive, Trail Kit 01 › Final Kit › etsy and › store.

**Etsy delivery and description.** The download is two files: the Start Here PDF and the full kit PDF, so buyers have the main product inside Etsy even if they never open the kit page. The description follows one order: a one-line hook · who made it (Transition Trails, a 501(c)(3)) · HOW IT WORKS (download from Purchases & Reviews in a web browser, because the Etsy app can't download; open Start Here for the link and code; follow the kit; use the kit page) · IN YOUR DOWNLOAD · ON YOUR KIT PAGE · WHO IT'S FOR · WHAT YOU NEED · GOOD TO KNOW (licence, support routes, not affiliated). Etsy's note to buyers for digital items is one note for the whole shop, so it stays general. Each edition has its own listing, because Etsy gives every buyer of a listing the same files whatever variation they pick. The working steps are in the trail-kit-etsy-listing skill.

**Penny visuals** are shared by every kit. Each one is a Content Item under the Salesforce Content Topic **Penny** (CT059), with its Drive link and a note on when to reuse it; the files live in the Penny assets folder, subfolder **Trail Kits** (https://drive.google.com/drive/folders/1QM8kid2yAdIHMM_PT5nAfVJWcjnoWumE). Check the topic first, then the folder, and make only what's missing. New Penny images are generated from `Penny_Welcoming_Portrait_1024.png` as the reference, and each new one gets its own Content Item under CT059.

**The standard Penny set.** Every kit uses the same Penny images in the same places, so a new kit needs no new Penny art:

| Kit page | Penny asset | How it's placed |
|---|---|---|
| Start here | CI0245 Pointing right (1024, transparent PNG) | 150 px, beside a one-line Penny welcome |
| Before you start | CI0287 Scene 01 Meet me on the trail | Banner at the foot of the main column |
| Prepare: what success looks like | CI0289 Scene 02 Choose the next step | Banner |
| Build 1 | CI0291 Scene 03 Try it together | Banner |
| Verify: test script | CI0296 Scene 05 Compare the evidence, revealed | Banner |
| When it goes wrong | CI0237 Scene 06 Pause and try again | Banner |
| Prove it | CI0293 Scene 04 Teach it back | Banner between the 90-second script and Penny's note |
| Go-live checklist | CI0241 Scene 08 Mark the milestone | Banner |
| Reflection | CI0309 Scene 09 Look back on the trail | Sidebar, 140 px tall, above Your notes |
| Next trail | CI0244 Celebrating with a trail map (1024, transparent PNG) | 150 px, beside the closing checklist |
| Kit page and video | CI0243 90-second thumbnail (cream JPG); CI0298 transparent version for layering | Not printed |

Banners are the 1920 x 1080 scene stills, exported at 1200 px wide JPG, set full column width, 118 to 136 px tall, `object-fit: cover` with the crop set so both faces show, 10 px radius, pushed to the bottom of the main column. In every scene the learner does the work and Penny watches; she never touches the keyboard. **Penny beats for video and audio.** Seven reusable beats, each a still, a silent motion clip and one approved Penny voice line (voice TJz0pp7opUc4JvMXMXob, eleven_v4). The lines name no feature, so they're recorded once and reused in every kit; never re-record them per kit.

| Beat | Still / motion | Voice | Penny line |
|---|---|---|---|
| 1 Welcome | CI0287 / CI0288 | CI0301 | "Hi, I'm Penny, your trail guide, and today you're building something you can show an employer. Ready to start?" |
| 2 Plan | CI0289 / CI0290 | CI0302 | "Before you click anything, decide what this should do and who it's for. Who will notice first if it works?" |
| 3 Build | CI0291 / CI0292 | CI0303 | "Now you build it one step at a time, and check each one before you move on. What do you expect to see next?" |
| 4 Test | CI0296 / CI0297 | CI0304 | "A test that's meant to fail tells you as much as one that's meant to pass. Which result would surprise you?" |
| 5 When it breaks | CI0237 / CI0238 | CI0305 | "Something didn't work, and that's part of the trail. What changed since the last time it worked?" |
| 6 Prove it | CI0293 / CI0294 | CI0306 | "The part people remember is the decision you made, not the button you clicked. Which decision are you proudest of?" |
| 7 Milestone | CI0241 / CI0242 | CI0307 | "You planned it, built it and proved it on your own. Who will be the first person to see you do it on real work?" |

Build With Me: beats 1 and 3, the kit's screen recording, then beats 4, 6 and 7. The 90-second video opens on beat 6. The audio companion opens on beat 1 and closes on beat 7. Only the screen recording and the kit-specific narration change per kit.

**Thumbnail series.** All kit media covers share one layout: cream #FBF7F0, the deep teal #2F6F7E trail line, Penny on the right, open space for a title added in Canva per kit. 90-second video: CI0243 (1920 x 1080 JPG). Build With Me: CI0312, Penny with a laptop, 1920 x 1080 JPG. Audio companion: CI0313, Penny with headphones, 3000 x 3000 JPG. The art never changes between kits; only the title text does. The older studio stills (08 to 14 and A-series, marked "Cataloged still; check") are not used in kits until they're reviewed against the current Penny.

## Build With Me video: the Penny's Expedition layout pack

Every Build With Me video is assembled in Descript (Transition's Drive) on the **Penny's Expedition** layout pack. It uses the "Trail" look: cream and Trail Green grounds, Sky Blue topographic contour lines, layered hills (Sky Blue, Deep Teal, Trail Green), a dashed trail-progress line with Clay waypoints, and Penny in cream-bordered frames. Fonts are Poppins (headings) and Open Sans (body and captions), uploaded to the pack as .ttf files because the Descript plan has no Brand Studio. Sun Amber appears once, on the end card button.

### Layouts and what each must be given

| Purpose | Layout | Must be filled with |
| --- | --- | --- |
| Opening title | Trail Intro | Kit title, learning outcome, welcoming Penny portrait, the pacing line "Pause after each step, or play at 0.75x." |
| Lesson overview or section start (the 7 Penny beats) | Trail Beat | Section title, short supporting line, matching trail illustration |
| Penny introduces a build step | Beat With Video | Short title, pointing Penny portrait or a chosen motion clip (audio muted) |
| A concept explained beside Penny | Guide Camera | Explanation text, Penny presenter image |
| Software demonstration | Step Screen | The real screen recording or screenshot, "Step N" label, the instruction, an accurate progress label ("Build · 6 of 16") |
| Planning or evidence page | Kit Page | The kit page image, zoomed one section at a time, plus the instruction |
| Compare a result or show a checklist | Side By Side | Result screenshot, expected outcome or checklist text |
| Troubleshooting section card | Classic Beat | Troubleshooting title, short supporting text |
| Closing milestone and next step | Trail Outro | Celebrating Penny cut-out, closing line, the exact call to action with the kit page's short URL and QR code |

A screen layout always gets a real lesson visual: never a blank slot, never a picture of the layout itself. A Penny illustration can sit beside a demonstration but never replaces the Salesforce screen when the viewer needs to see it. Don't use Giving Tuesday or donor assets in Trail Kit videos. Penny assets: welcoming portrait to open, pointing for guidance, celebrating to close; other scenes by their reuse note under the Penny Content Topic (CT059).

### The production handoff (required before assembly)

Assembly guesses cause rework, so every video starts from a complete handoff. "Apply the pack" is never enough on its own.

1. **Video specification:** title, kit number, learning outcome, 1920 x 1080, layout pack Penny's Expedition.
2. **Final audio:** the approved ElevenLabs takes, numbered by section, with which take is approved.
3. **Matching transcript:** the exact words in the delivered audio, by section, never an earlier script draft.
4. **Scene manifest:** one entry per scene, using the fields below.
5. **Media files:** the actual files (Penny images, screen recordings, screenshots, kit page images), never folder links alone.
6. **Audio rules:** timing is locked. No narration cuts, regeneration, pause removal, speed changes or added length without approval. Visuals fit the audio. Motion clip audio stays muted.
7. **Completion checklist:** no placeholders, missing images, sample copy, unreadable crops, caption collisions or unintended audio; progress labels correct; narration timing unchanged.

Scene manifest fields (write "none required" for an empty area, never leave it blank):

```text
SCENE: 01 - Welcome
BOUNDARY: Start: beginning of narration | End: after "Ready to start?"
LAYOUT: Penny's Expedition / Trail Intro
ON-SCREEN TEXT: Eyebrow: TRAIL KIT 01 · EINSTEIN ACTIVITY CAPTURE | Title: Build With Me | Line: <learning outcome>
PENNY ASSET: Penny_Welcoming_Portrait_1024.png
LESSON VISUAL: none required
SOURCE IN/OUT: none required
CAPTIONS: synchronized narration; keep clear of the title and Penny
AUDIO: approved narration unchanged; no added audio
```

Timestamps come from the final audio's measured durations, never estimates from the script. When timing isn't measured, use a unique opening and closing phrase from the transcript.

### Assembly: Claude renders the picture, Descript finishes

Decided Nov 29, 2026, after a Descript AI editor build of Kit 01 shifted scenes, lost captions and cost about 290 credits. The AI editor works for about 10 minutes per run, keeps no memory between runs and numbers scenes by position, so it can't be trusted to place 49 scenes.

1. Claude renders every scene from the handoff in the Penny's Expedition design (same colors, fonts, trail line, hills and Penny frames), timed from the narration transcript's word timings, and checks every frame.
2. The finished picture goes into a new Descript composition, muted, on an overlay track. The locked narration sequence goes on the script track.
3. One short AI editor run adds captions in the bottom 180 px and fixes transcript wording. Captions are the only editable layer.
4. Slide text is part of the picture. A wording change means Claude re-renders that slide, which takes minutes.
5. The renderer lives in this repo at `tools/bwm-render/` (shot list, renderer, assembler). Each kit gets its own shot list.

The Descript layout pack stays the reference for the look and for videos built by hand. When a video is built in Descript by hand, keep text and layout graphics as editable layers, save recurring Penny elements as fixed layers ("Keep as is") and lesson visuals as placeholders ("Turn into placeholder").


## YouTube publishing standard

Every Transition Trails video gets a publish sheet built from this template. Claude fills it from the video's Content Item and transcript. Angela pastes it into Descript's YouTube export (web app) or into YouTube Studio.

**Paid kit videos stay Unlisted for good.** Build With Me, the 90-second video and the audio companion are part of what buyers pay for, so they are never made Public. Unlisted keeps them out of search, the channel page and recommendations; they are linked only from the code-gated kit page. Unlisted is not private: anyone holding the link can watch or share it, so the link never appears on Etsy, social posts or public pages. Only marketing videos (trailers, teasers, short clips that sell a kit) go Public, and only with Angela's OK.

### Title
- Pattern: `[Series]: [Outcome] | [Kit or trail]`
- 70 characters or fewer, so it isn't cut off in search.
- Example: `Build With Me: Turn On Einstein Activity Capture in Salesforce | Trail Kit 01`

### Description (always in this order)
1. **Hook:** one or two sentences. What you'll do and what you leave with.
2. **Pace line (Build With Me only):** `Pause after each step, or play at 0.75x.`
3. **Kit link:** `Get the kit: [kit page URL]`
4. **Chapters:** one line per Penny beat, starting with `0:00`, in `m:ss Title` format. At least three chapters, each at least 10 seconds long.
5. **Standard footer** (same on every video):

```
About Transition Trails
Transition Trails is a Texas 501(c)(3) nonprofit that teaches tech skills that pay the bills.
Learn more: https://transitiontrails.org
Support our learners: https://transitiontrails.org/donate
Questions or a problem with a kit: support@transitiontrails.org
```

6. **Affiliate note:** only when the description has affiliate links: `Some links above are affiliate links. Transition Trails may earn a small commission at no extra cost to you.`

### Upload settings
| Setting | Standard |
| --- | --- |
| Tags (base, always) | Transition Trails, Salesforce admin, Salesforce tutorial, career change, Trail Kit |
| Tags (per video) | 5 to 8 for the topic, e.g. Einstein Activity Capture, Salesforce setup |
| Category | Education |
| Video language | English |
| Audience | No, it's not made for kids |
| Visibility | Paid kit videos: Unlisted, permanently. Marketing videos (trailers, teasers): Unlisted until Angela approves, then Public |
| Playlist | One per series: Trail Kits, Build With Me Foundations |
| Thumbnail | 1280 x 720, 16:9, JPG or PNG, added in YouTube Studio (Descript thumbnails don't carry over) |
| Captions | Descript captions in the picture; also upload the SRT in YouTube Studio when available |

### Record keeping
- The YouTube link goes on a Content Item Publication record (Platform YouTube, Location = the link, Date Uploaded). Status Published means it's live where it belongs: on the kit page for a paid video, public for a marketing video.
- The publish sheet is added to the Content Item's details.

### Two ways to upload
- **Descript export to YouTube:** web app only, and only for the channel owner (Brand and shared-access channels aren't supported). Paste the publish sheet into the export panel. YouTube Studio upload defaults do not apply to this route.
- **YouTube Studio upload:** download the MP4 from Descript and upload it. The channel's upload defaults (below) fill in the standard fields automatically.

### YouTube Studio upload defaults (set once)
YouTube Studio → Settings → Upload defaults.
- **Basic info:** Title blank. Description: the standard footer above. Visibility: Unlisted. Tags: the base tags.
- **Advanced settings:** Category Education. Video language English. Leave the license and comments settings as the channel has them.

## Kit package and file naming

Every kit edition ships as one package that is uploaded to the website in a single step. File names carry the kit page slug, so a file can't end up on the wrong kit: /admin/kits rejects any file whose prefix doesn't match the kit being edited.

```
<slug>/
  store/      <slug>_store-01-cover.webp … <slug>_store-NN-<what>.webp, <slug>_store-preview.mp4
  downloads/  <slug>_full-kit.pdf, <slug>_start-here.pdf, <slug>_it-approval-request.pdf, other <slug>_*.pdf|csv
  audio/      <slug>_audio-01.mp3 … <slug>_audio-NN.mp3
  media/      <slug>_penny-portrait.png
```

| Prefix pattern | Goes to | Visibility |
|---|---|---|
| `<slug>_store-NN-*` (image) | Store gallery, in NN order; 01 is the cover | Public |
| `<slug>_store-preview.mp4` | Store preview video | Public |
| `<slug>_*.pdf`, `<slug>_*.csv` | Kit page downloads | Private, unlocked buyers only |
| `<slug>_audio-NN.mp3` | Audio companion, track NN | Private, in-page player only |
| `<slug>_penny-portrait.*` | Kit page portrait | Private |

- **Slugs:** `tk-NN` for the Learner edition, `tk-NN-np` for Nonprofit, using the kit's full number (`tk-101`, `tk-201-np`), and a short code for resources (`tk-27-adm`).
- **Uploading:** open the kit in /admin/kits, use **Upload kit package**, check the summary (photos, preview video, downloads, audio, portrait, anything skipped) and Save. The site measures sizes and writes the Files, Audio and Photo JSON. The JSON boxes under Advanced are a fallback only.
- **Versions:** the package name has no version, so links never change; an update re-uploads the same name. The version lives in the kit's Version and Updated date fields and in the Drive master copy.
- **Drive master copy:** every finished file is saved, as soon as it's approved, in the kit's `Trail Kit NN › Final Kit` folder, which mirrors the package with versioned names (`TK-NN-ABBR[-NP]_<Edition>_v<version>_<Part>.<ext>`, for example `TK-01-EAC_Learner_v1.0_Full-Kit.pdf` and `TK-01-EAC_v1.0_Audio-01_Welcome.mp3`). The layout is always the same:
  - `Final Kit/`: the full kit PDF for each edition
  - `downloads/`: Start Here per edition, templates, the test data CSV and the kit page portrait
  - `audio/`: the audio companion tracks
  - `store/`: website store photos and their alt text JSON
  - `etsy/`: Etsy photos and the listing video
  - `media/`: finished kit videos under their Content Item names
  Working material stays in the kit's other folders. A new version is a new file; nothing is overwritten or deleted without Angela's OK.
- **Check before handing over:** every file opens, every name carries the right slug, and the store photos show this kit. Store photos are real images of what's included, never the paid PDFs.
- **Kits made before this standard** (TK-01) keep their existing storage keys; new uploads for them follow the prefix rule.

## Salesforce launch records

A kit becomes a product in TTProd, and these records are kept current while it's built, not only at the end.

- **Product2, one per edition** (`TK-NN-ABBR`, `TK-NN-ABBR-NP`): Family Digital Product, Delivery Type Download, Access Duration Lifetime, Audience Public. Price book entries: Trail Kits Founding (founding price), Standard and Digital Products (regular price). Content Delivery Status moves Draft → Building → Ready → Live. At launch: Active, Live, Learner Access Enabled, Availability Date, Storefront URL (the Etsy listing) and Fulfillment Notes (prices, Etsy link, download files, kit page, Drive master folder). An edition stays inactive until its own kit page and listing exist.
- **One product build Case per edition** is the overarching request: Business Change, Feature Request, Product = the edition. Subject `New product: Trail Kit NN <Feature> (<Edition>): build, marketing and launch`, with a BUILD / SALES CHANNELS / MARKETING / OPEN checklist that names Content Items. Every other Case about the kit points to it as its parent. The product isn't officially live until the list, marketing included, is done. Kit 01 Learner: Case 00001344. Cases about Trail Kits in general point to the TK-CATALOG product.
- **Content Items** for everything the buyer or the public gets: kit PDF per edition, Start Here, each video, the audio companion, test data, each template, the Etsy listing images and video, and the Etsy listing description and download files. Format, Length (minutes or words), Status, Content Location (the Drive master), Summary, and the Etsy link in Content Details.
- **Product Content Items** link each Content Item to the edition in buyer order: Required for the kit PDF, Start Here, Build With Me and test data; Access Level Standard for buyer content and Internal Only for marketing.
- **Content Item Publications** record each channel (YouTube, Etsy). Etsy isn't a Platform value yet (requested in Case 00001290 item 6); until it is, the Etsy link goes in Content Details.
- **Org changes go through a Case** (the open Content Item changes Case or a new Platform Change Case), never straight into setup.

## Delivery and support

Etsy delivers the Start Here PDF and the full kit PDF. Everything else (test data, templates, videos, audio, updates) lives on the kit page behind an access code, separate from the product code. Order or download problems go to Etsy Messages. A problem in the kit goes to the kit page's Report an issue form, which reaches support@transitiontrails.org and opens a Problem case. The kit never promises one-on-one help.

---

## Reporting this unlocks

Because kits are Product2 records with real children, Trail OS can answer questions the PDFs never could: which kit sells best per channel; which affiliate partners earn; whether kit buyers convert into program learners and at what rate; which feature areas have no kit yet. The `Next_Kit_Code__c` chain and each edition's own Etsy coupon are what make that attribution possible — which is the real reason each edition gets its own coupon rather than sharing one.
