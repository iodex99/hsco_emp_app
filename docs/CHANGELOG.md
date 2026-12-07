# Changelog

## 1.17.0 — 2026-12-07 — Leaves taken and Comp-offs earned cards; quarter / half year / year / all / custom periods
Owner: "a third box 'leaves taken' … the total headcount will be in red and the total number of leaves taken will be
in grey … upon clicking the box details shall open" / "the 'comp offs earned' box … under hours needs to be shifted to
the attendance as it is" / "let the user select the period … quarterly, half yearly, yearly, everything, even … only
certain month … also the reports generated also shall work on the same lines".
- **Attendance** now has four boxes in one line: Leave deductions · Unapplied leave (absent) · **Leaves taken**
  (headcount with leave or comp-off taken, in red; the days in grey) · **Comp-offs earned** (moved from Hours, same
  figures). Every box opens its list of people: leaves taken with Leave / Comp-off / Total columns and a total row;
  on a month, deductions and unapplied leave also link to the payroll leave sheet filtered to them.
- **Period** selector on the Overview: Month · Quarter · Half year · Year · All months · Custom (from / to months).
  Quarters, halves and years are the financial year (April–March): October 2026 → Q3 FY 2026-27 (Oct–Dec 2026),
  H2 FY 2026-27, FY 2026-27. Only calculated months count ("1 of 3 months calculated").
  - Over several months each person's months are combined: days, hours and counts added up, averages weighted by days
    present; head count = different people; the daily chart becomes **Attendance by month**.
  - Comparison with the **previous quarter / half year / year / period** — only when that period has as many
    calculated months (3 months against 1 would mislead).
  - The month-end checklist and *Lock month* show on a single month only.
  - **Excel** of the period: Contents, **Summary** (every figure month by month, the whole period, the period before
    and the change), **Employees** (each person's months added up), **Month by Month** (deduction and leaves taken
    per month), **By group**, **Headcount Movement**. File: `Attendance MIS - Aug-Oct 2026.xlsx`.
  - **PDF ▾ This page** prints the period as shown; *Full report* stays a single-month report.
  - The month picker at the top keeps the chosen kind (e.g. stays on Quarter).
- CI: the step that names failing tests no longer stops on non-ASCII text in a test message.

## 1.16.3 — 2026-12-03 — one "Where headcount punched" list; checklist downloads the Excel only
Owner: "remove the pdf button from the progress bar" / "club wfh and on duty in the above list only with the list and
remove "permission" the word and it as a category and the total shall come down below with the whole total".
- Month-end checklist, step 4 *Download & share*: only the **Excel** button (the PDF stays in the page's PDF menu).
- **Where headcount punched**: WFH and On Duty are rows of the list like the places (headcount, days), all sorted by
  headcount; the *Permission* heading is gone (also from the click-through title). The **Total** row is last and
  covers everything: everyone in the list once, all punches and the WFH / On Duty days. Where WFH / On Duty come
  from (Permission Report or tagged sign-ins) is in the "i" and on each row's tooltip.

## 1.16.2 — 2026-11-28 — "people" → "headcount" everywhere
Owner: "the word "people" changes to "headcount" everywhere" / "in the downloaded excel as well".
- Every count of employees reads **headcount**, singular or plural: "42 headcount", "1 headcount", "Total · 97
  headcount" (pages, tiles, cards, lists, click-through panels, tooltips, PDFs).
- Column headers *People* → **Headcount** (By group, Groups compared, places, holiday-list and category tables).
- Excel: sheet *People Movement* → **Headcount Movement**; Board Summary rows ("Headcount present all days",
  "Headcount with unapplied leave (absent)", …), column headers, sheet guide and titles; the punches & locations
  workbook's place tables.
- Exception wording (e.g. "Phone used to sign in for several headcount") and import notes follow.
- "Person" meaning one individual ("each person's required hours", "By person") is unchanged.
- *Where people punched* → **Where headcount punched**: the figures column widened so "93 headcount · 3848 punches ·
  100%" fits.

## 1.16.1 — 2026-11-27 — Import files lists all six greytHR reports
Owner: "here there should be 6 reports now right?" — *Every month, export these from greytHR* now lists Attendance
Muster Report and Employee Swipe Details (required), Date Of Joining Report, Date Of Leaving, Permission Report and
Attendance Summary Report (optional), in three columns. User guide month-end step updated.

## 1.16.0 — 2026-11-27 — Date of Leaving and Permission reports, new checklist, Overview reorganised
Owner's list (with screenshots of the Overview).
- **Two more greytHR reports** (recognised automatically on Import files):
  - **Date of Leaving** — the whole list since the start comes every time; only the employees the app knows are
    used (their date of leaving is recorded / corrected, they are marked left), the rest (people who left before the
    app) are left out and counted in the import note. Days after the leaving date no longer count as attendance or
    unapplied leave. Leaving dates are shown on the Overview (Left employees list, Headcount tab), the employee page and
    Employees. Deleting the upload puts the earlier dates back.
  - **Permission Report** — WFH, On Duty and Regularization requests by day with their workflow status. Approved and
    applied requests count; withdrawn and rejected do not. New Excel sheet *Permissions* (every request, *Counted*).
- **Overview, top row**: Unapplied leave box removed (it is a card in the Attendance tab); **Total head count** opens
  the list of everyone; *Total attendance* no longer shows the present days.
- **Month-end checklist**: 1 Import · 2 Review exceptions · 3 Corrections — a **Made in greytHR** button confirms
  the corrections are made in greytHR (green; *Undo*) · 4 Download & share — **Excel** and **PDF** buttons; only a
  download from here turns the step green · 5 Lock month. Each confirmation is audit-logged.
- **Cards**: *Exceptions to review* removed; *Leave deductions* and *Unapplied leave (absent)* moved into the
  Attendance tab; unapplied leave now in the same style as leave deductions ("8 people · 53 days").
- People card next to Needs attention removed; **Needs attention** moved to the bottom of the page. Tabs: Attendance ·
  Punctuality · Work location · Hours · **Headcount** (was People) · **By group** (moved last).
- **Daily attendance**: WFH is a bar (stacked with present, leave and unapplied leave), no line.
- **First punch of the day**: four ranges — 09:30–10:00, 10:00–10:30, 10:30–11:00, after 11:00 — counting **people**
  by their usual (average) first punch; click for who. **Late arrivals by weekday**: more than 1 h late (was 15 min).
- **Where people punched**: people first (bold), then punches and share; *Permission* is a heading without numbers,
  with **WFH** and **On Duty** under it (people, days) — from the Permission Report when imported, else from sign-ins
  tagged Work from home / On-duty. Sign-ins tagged "Permission" are no longer a row of their own.
- **Late sitting** = a present working day with more than the person's required hours per day (their minimum-hours
  policy / own / category / firm) **+ 1 h** — not a clock time (setting: *Late sitting: worked more than required by
  (min)*, default 60). Calculation rules version 14: open months recalculate once after the update.
- **"Insights" renamed "Details"** (menu, page, PDF, full report).
- Full-report PDF: a report page slow to come up (busy server) is tried again (up to 3 times) instead of being left
  out of the report silently.

## 1.15.0 — 2026-11-27 — month at a glance first, last-month comparisons everywhere, lock month, logo in reports
Owner's list (with screenshots of the Overview).
- **Overview — the month at a glance comes first**: Total head count, New joinees, Left employees, Total attendance
  (% and present days), Present all days (people present on every working day; click for the list) and Unapplied leave
  (absent) — each with **▲ / ▼ vs last month**. Leave days, comp-offs and "no attendance for the month" tiles removed;
  the Attendance tab now starts with the daily chart.
- **Unapplied leave (absent)** — "absence" → "absent" everywhere (pages, Excel, PDF, rules). The card shows the
  **people in red bold** and the days in grey beside it; the comparison with last month is on the people.
- **Comparison with last month in every report**: Overview (all tiles and cards), Insights (all 8 cards and the small
  figures), Payroll leave sheet, Punch exceptions, Locations (when last month has data), the employee page (against the
  person's own last month), the PDFs, and the Excel *Board Summary* (columns: this month · last month · change).
  Nothing is shown when there is no earlier month.
- **Punctuality**: *Late sitting > 10 days* — the number of **people** who sat late on more than 10 days (was a count
  of days); click for who.
- **Daily attendance chart**: dates in red, day initials in grey (also in the PDF).
- **Hours tab**: *Days worked on off-days / holidays*, *Excess hours sum* and *Shortfall hours sum* removed; new
  **Hours shortfall > 20 h** and **Excess hours > 20 h** (people, click for who); **Comp-offs earned** shows the people
  in red with the comp-off days below.
- **Trend** tab removed from the Overview (Insights keeps its own 12-month trend tab).
- Work anniversaries: "yr" → "yr(s)".
- **No "DRAFT"** in the Excel file name, titles, footers or sheets. A locked month says "(locked)" in the titles and
  "- Locked" in the file name: `Attendance MIS - October 2026.xlsx` / `Attendance MIS - October 2026 - Locked.xlsx`.
- **Lock month after the MIS**: a *Lock month* button on the Overview (and the payroll sheet); "Finalise / re-open"
  are now **Lock / Unlock** throughout (status badge *Open* / *Locked*, month picker "· locked", checklist step
  *Lock month*, audit log *Locked month* / *Unlocked month*). Locked: imports and corrections closed until an admin
  unlocks (with a reason), exactly as finalising did.
- **Firm logo in all reports**: PDF cover and every page header, and the top of every Excel sheet (payroll workbook and
  punches & locations workbook). Excel needs a PNG: the browser of the first HR / admin who opens the app after the logo
  is set makes a PNG copy and sends it to the server once (`branding/raster.png`); a PNG logo is used as is.
- Fixes found while checking: the PDF logo was blocked by the page's image policy (blob URL) — now loaded from the
  app's own address; an unlocked month no longer says "Open by …".

## 1.14.0 — 2026-11-26 — holiday on a weekly off, minimum-hours policies, renamed "Attendance MIS"
Owner: "if in the holiday calendar, a holiday is falling on a weekly off of the firm, then … it shall be counted as a
weekly off and not as a holiday / allow the user to set additional policies for minimum hours to be targetted to
certain employees … multiple such minimum hours policies … the affect will be everywhere / change the name of the tool
to "Attendance MIS" also the names of exported files".
- **Holiday on a weekly off = weekly off** (not in Total Week Days or Holidays; a note on the day). People with a working
  pattern of their own: the pattern decides. People following greytHR (whose muster shows H on such a day): their
  weekly off is read from how greytHR marks the same weekday for them that month — Saturdays the office is open and
  closed kept apart — else from the 3 months before (the one 1st Saturday of a month), else the firm's (Sundays and
  the Saturdays the office is closed). Real October data with test holidays on Sun 11, Sat 17 and 1st-Sat 3 Oct:
  Sunday and closed Saturday became weekly offs for everyone; the working 1st Saturday stayed a holiday except for
  the people whose 1st Saturday is off. Calculation rules version 13.
- **Minimum hours policies** (Rules & calendars → *Minimum hours*): create any number of named policies (e.g. "8-hour
  day" = 8 h; 7:30 also accepted), add employees to each (search + group filter; someone already in another policy is
  moved), remove them, rename / change the hours, delete. Also chosen on the employee's page. A policy decides the
  person's hours per day over their own value, their category and the firm's 8.5 h — required hours, shortfall,
  deduction, payroll sheet (new *h / day* column, policy values in purple), employee page, Insights, Excel (column T and
  *Rules Applied*), PDFs. Every change is audit-logged and recalculates the draft months.
- **Renamed "Attendance MIS"**: sidebar, browser tab, sign-in page, Excel titles and properties, PDF header / footer /
  cover, installer messages and the desktop icon ("Attendance MIS"; the old "HSCO Attendance" icon is removed on
  re-install). Downloaded files: `Attendance MIS - October 2026 - DRAFT.xlsx`, `Attendance MIS - Punches and locations -
  October 2026.xlsx`, `Attendance MIS - Employee master template.xlsx`, `Attendance MIS - <table> - <time>.csv`,
  `Attendance MIS - <page> - <time>.pdf`. (The Windows task names stay, so installed servers keep updating.)

## 1.13.1 — 2026-11-24 — the PDF rebuilt; a full report with every report; Attendance rate card removed
Owner: "the pdf is not rendering properly, need to really work upon it, i want all the reports in it, and before
committing … check each and every page thoroughly" / "remove the attendance rate card from the overview section".
- **PDF ▾ → This page** (every tab, rows as filtered on screen) or **Full report**: one PDF with a cover and contents
  (page numbers, clickable), then Overview, Insights, Payroll leave sheet, Review queue, Punch exceptions, Locations
  and Reconciliation — each report starting on a new page. On the October data: 113 pages.
- What was wrong and is fixed: charts that printed half-drawn or empty (tenure, hours, groups) — every chart is now drawn
  again at print size with animation off; chart titles separated from their chart; tab headings alone at the bottom of a
  page; ranked lists printing only the top 10 shown on screen — they print everyone with the total; badges running into
  the next word ("CriticalNo attendance", "−6 h1 d"); screen hints ("click a bar to see who") in titles and notes; empty
  tool columns in tables; dates, times and names wrapping onto two lines (short columns now sized to their content, so
  the punch-exceptions list fits ~34 rows a page); the heatmap without its colour key; the Review queue's type list;
  a one-line note alone on a page.
- Found while checking: the Punch exceptions *By employee* total for WFH deduction showed `1"` instead of `1 d`, on
  screen too (an escaped attribute) — fixed.
- **Overview**: the *Attendance rate* card is removed from the top row (still under the Attendance tab).
- The app's pages may be framed by the app itself (needed for the full report): `frame-ancestors 'self'`,
  `X-Frame-Options: SAMEORIGIN` (was none / DENY); other sites still cannot frame it.

## 1.13.0 — 2026-11-23 — no LOP, "Unapplied leave (absence)", OTHERS ignored, click-through, totals, "i", PDF
Owner: "remove LOP completely / Unauthorised absence shall be renamed to unapplied leave (absence) everywhere / … when
the user clicks on any of the field, it shall show those employees properly filtered out / employees with the group
OTHERS shall be exempted from the app … they dont concern us / missing punches and present without any punch to be
removed from everywhere / … tables … filter by group (multiple selection) / bar graph … besides the date, need to show
the day … everywhere / pie chart … can be represented in a much better way … how many WFH instances … from which
employees and how many were over limit / by group & category: only keep one table for group … heading 'by group' /
when clicked on these bars, shall show the data of those exact filtered out employees … across the app / wherever …
give 'total' / an 'i' button … how it is calculated / one more option 'PDF' … all the colored charts, tables, cards".
- **LOP removed**: LOP / LWP = leave (column G, unchanged figures); no LOP column, KPI, chip, flag or setting.
- **Unapplied leave (absence)** replaces "unauthorised absence" (and Insights' "unplanned absence") everywhere.
- **OTHERS ignored**: Settings → *Groups ignored by the app* (default OTHERS) — such employees are never calculated,
  listed, counted, searched or exported; Employees page shows how many and can list them.
- **Missing punches / present without any punch removed** everywhere (flags, counts, lists, chips, calendar, Excel,
  Punch exceptions, attention score — its 10 points moved to unapplied leave +5 and hours +5).
- **Click-through**: Overview *Needs attention* types open exactly those people with the detail (and can filter the payroll
  sheet to them); every chart bar / segment and every By-group row opens the people behind it (searchable, filter by
  group, CSV, total); trend / history charts open the clicked month.
- **Chart tooltips** name the day ("Thu 9 Oct 2026"), show every series and the total; single-series bars show the share.
- **Work location**: the doughnut became a ranked bar list (punches, share, people, total); the WFH card shows WFH days,
  people who worked from home, people over the limit (and days over) and every WFH person with an "over" badge.
- **By group** only (category tables removed on the Overview, Insights and in the Excel).
- **Group filter** (several groups) and a **total** on every ranked list; totals added to tables that lacked them.
- **"i" explanations** on KPIs, cards, tabs and figures (Overview, Insights, payroll sheet, employee page, Punch
  exceptions, Locations, Review queue, Reconciliation, Downloads).
- **PDF** next to Excel (Overview, Insights, Payroll leave sheet, Punch exceptions, Locations): every tab, coloured
  charts, cards and tables, A4 landscape with page numbers — made in the browser (vendored jsPDF 2.5.2 + AutoTable
  3.8.4, MIT), nothing leaves the server.
- Calculation rules version 12 (draft months recalculated once after the update).

## 1.12.1 — 2026-11-23 — place names missing on a fresh install (fix)
Owner: "the location package basically the name of the locations is not showing on the client side instance".
- Cause: Install.cmd copied the app with `robocopy /XD data`, which skips **every** folder called `data` — including
  `app\data`, the bundled offline place-name file (`in_places.csv.gz`). Without it every punch was stored with its
  bare coordinates, and those coordinates were cached as if they were names.
- Installer: skips only the package's own top-level folders (`data`, `.venv`, `reference`, `exports`, `backups`, …,
  by full path) and stops with a clear message if the place-name file did not arrive. The CI install job checks it.
- App: coordinates are no longer cached as a place name; at every start, punches still shown as coordinates (any
  month) are named from the offline file as soon as it is there — draft months are recalculated, figures unchanged.
- Settings → Place names shows a red warning when the place-name file is missing on the server.
- Client servers: installing this update (the update banner) brings the file and fills in the names automatically
  at the restart — nothing to re-import.

## 1.12.0 — 2026-11-23 — RH earned holiday, a two-type review queue, movable data folder
Owner: "the status code in muster report RH shall be considered as an earned holiday and no absence shall be
registered on that day … if those employees have worked on those days, no comp offs are to be given / in the review
queue, by type, we need only 2 types — WFH above monthly limit and group not set … others shall be auto reviewed /
give an option in the app for the user to set the data folder location".
- **RH (restricted holiday)** in either session of the muster: the day is that person's holiday — not a working day,
  so no absence, no leave and no hours owed. If they worked that day it is off-day work but **earns no comp-off**
  (the day says so). Works whatever the status-code list in Settings says. Calculation rules version 11.
- **Review queue**: only **WFH above monthly limit** and **Group not set** wait for a review. Every other exception
  is reviewed automatically — still shown on the employee's page, on the Overview ("auto-reviewed") and in the
  Excel *Flags* sheet ("Reviewed automatically"); the sidebar count and the month-end checklist count only the two.
  **Waive** (hours-shortfall deduction) moved to the employee's page → *Leave & comp-off* → *Waive*.
- **Data folder** (Settings → Security & system, admins): shows where the data is, its size and free space; *Move the
  data here* copies everything (database checked) to a new or empty folder — another drive is fine — and the app
  restarts on it; the old folder stays as it was with a MOVED.txt note. Re-running Install.cmd keeps the new folder.
  (On a server updated from an older version, restart the server once before the first move.)

## 1.11.0 — 2026-11-23 — delete an upload together with its data
Owner: "give option to delete uploaded files which shall also delete the data imported from the file".
- Import files → **Import history** → the bin icon on an upload → a panel says exactly what goes (e.g. "Removes 2,988
  attendance days of October 2026") → reason (required, audit-logged) → **Delete upload and its data**.
- What "its data" means: **monthly files** (Attendance Muster, Swipe Details, Attendance Summary, manual MIS) — the
  rows that file brought in (if a later file already replaced them, nothing); the month is recalculated, or goes back
  to "waiting for files" when no attendance is left. **Holiday lists** — the holidays the file added or changed.
  **Employee master / category report / joining-dates report** — the employee details it changed go back to what
  they were (unless someone edited them since) and employees it added go (when no other file has data for them).
- A small correction file (one person's days) removes only that person's days when deleted; the rest of the month
  stays. To get earlier figures back, upload that file again. Corrections, reviews and settings are never touched.
- Finalised months: no delete (re-open the month first).
- Every imported row now records the upload it came from. On update, rows imported earlier are linked to the latest
  upload of their kind for their month; holiday lists and employee files imported before this version can't be
  traced to their rows — deleting them only removes the history entry (the panel says so).

## 1.10.0 — 2026-11-23 — two-step verification removed
Owner: "remove 2fa completely from the app".
- Sign-in is **user name + password** and straight into the app. Gone: authenticator-app codes, security keys /
  passkeys / Windows Hello, emailed codes, recovery codes, the forced set-up at first sign-in, *Reset two-step
  verification* (Users), the 2FA switch and the email-server (SMTP) settings (Settings → Security & system), and
  `app.cli reset-mfa`.
- Kept: strong-password rules, lockout after failed attempts (Users → Unlock), sessions that expire, the forced change
  of a temporary password (now straight after signing in with it), and the audit log of every sign-in.
- The account menu has **Change password** (was *Security & 2FA*); the page is just the password form.
- Update: the stored 2FA secrets, recovery codes and email codes are deleted, and the email-server settings (incl. its
  password) are dropped — recorded in the audit log (*Two-step verification removed*). Python packages PyOTP,
  qrcode and webauthn are no longer needed.
- Test only: the update test's "Updated to …" check failed once on GitHub (the page's own reload after an update
  can land just after the test resets it); it now retries up to 3 times.

## 1.9.2 — 2026-11-20 — installer: Remote Desktop first
Owner: "they use RDP, so the user will access it via RDP only … also, when I start the app on my PC it opens a command
prompt, will that be the case on the client side as well".
- The installer's closing message and READ ME say it plainly: with Remote Desktop nothing else is needed — every user
  of the server has the **HSCO Attendance** desktop icon; the office-PC folder is only for PCs that open it over the
  network. On the server the app runs as a background task (no window, starts with Windows) — the command window
  seen on a developer PC came from that PC's manual start script, not from the server install.

## 1.9.1 — 2026-11-20 — one-click installation
Owner: "now I have to deploy it on the client side … I need the installation to be very very simple".
- **`Install.cmd`** in the release zip: double-click → asks for administrator rights → installs everything (copies
  the app to `C:\HSCO\app`, installs Python 3.13 if missing, packages, data folder, certificate, start-at-boot task,
  nightly backup, firewall) and asks only for the first administrator (password typed twice). Ends with the app open
  in the browser and an **HSCO Attendance** desktop icon. Safe to run again (repair / upgrade).
- **`C:\HSCO\Office PC setup`**: the certificate, *Set up this PC.cmd* (trusts the certificate for that user, adds a
  desktop icon, opens the app) and *READ ME.txt* — copy it to each office PC; no install there.
- The certificate covers the server's name, full name and IP addresses; it is trusted on the server itself.
- `-DryRun` (shows the plan), `-AdminUser/-AdminPassword` (unattended); an existing install keeps its folders,
  name and data.
- CI: every release is first installed from its zip on a clean Windows machine and checked over HTTPS (twice — the
  second run is a repair); releases are only published when that passes.
- `create-admin` asks for the password twice when typed.
- Found by the first CI install run (not released): started from a PowerShell 7 window, Windows PowerShell picked up
  PowerShell 7's modules and could not trust the certificate. Install.cmd now resets the module path and the
  certificate is trusted with Windows' own `certutil`.

## 1.9.0 — 2026-11-20 — holidays only by category; leave balances left to greytHR; Payroll Input split by cause
Owner: "for holidays they only need these fields: date, day, holiday, category, optional … holidays are targeted only
on the basis of category … in the payroll input sheet we need to see a bifurcation in a column as well as in remark if
there is a leave deduction because of WFH or shortfall of hours … remove Payroll LOP, Salary deduction, Leave balance
after … they want to calculate leave balances [in greytHR], so remove it from everywhere … Leave & Comp-off Ledger:
columns A–D and then only comp-off earned and comp-off taken".

**Holidays — by category only**
- Holiday files need only **Date, Day, Holiday, Category, Optional** (greytHR's Holiday List Importer files still
  work; their Location column is ignored). Several categories in one Category cell (comma-separated) put the holiday
  in each list; a blank category goes to the default list.
- Removed: targeting by location / group / named employee, the *Calendar* and *For …* columns, and the per-employee
  holiday calendar (employee form and employee-master template). The employee page shows which list applies.
- Rules & calendars → **Holiday for several categories** replaces *Targeted holidays*: date, name, optional, tick
  categories → added to each list (warns when a list had no holiday yet that year).
- The **holiday template** has only the five columns and is pre-filled with the lists in the app from this year on
  (re-importing it unchanged reports "no changes").
- One-time migration: targeted holidays for categories moved into those lists; others listed in the audit log
  (*Holidays moved to category lists*); employees' own calendars cleared. On the installed data: no targeted holidays;
  HS207's own calendar cleared — they now follow HSCO (CDTIPL) Boutique's list (October figures unchanged).

**Leave balances — removed everywhere (kept in greytHR)**
- No opening balances (route, form, import kind and template removed), no leave / comp-off ledger, closing balance,
  salary deduction, payroll LOP, leave liability or encashment; flags *Leave opening balance not set*, *Leave
  exhausted*, *Comp-off overdrawn* no longer raised. Settings: leave credit mode and the two "taken from leave"
  switches removed (paid leave per year stays for *Annual leave used* in Insights).
- Overview tile **LOP days** (approved in greytHR); payroll page drops *Leave bal.* and *Salary ded.*; employee page
  tile *Leave taken* and tab *Leave & comp-off* = this month's PL / comp-off / LOP / absence, the deduction split and
  comp-off earned / taken; Insights tile *Annual leave used* instead of *Leave liability*.
- Months are now independent: changing one month no longer recalculates the months after it (faster).

**Payroll Excel**
- **Payroll Input**: Employee No, Name, Group, Category, Location, **Hours shortfall deduction**, **WFH over-limit
  deduction**, **Total leave deduction**, **Remark** ("Hours shortfall: 3.37 h short of 120 h required → 0.5 day";
  "WFH over the limit: 4 WFH days, limit 2 → 2 extra × 0.5 = 1 day"). Linked to the payroll sheet; the parts add up
  to column V. Payroll LOP, Salary deduction and Leave balance after removed; only people with a leave deduction.
- **Comp-off Ledger** (was *Leave & Comp-off Ledger*): Employee No, Name, Group, Category, Comp-off earned, Comp-off
  taken.
- Payroll Leave Sheet: Leave Opening / Credit / Debit / Closing, Salary Deduction and Payroll LOP columns removed
  (Comp-off Earned, Flags, Category are now columns AA–AC). Contents shows the deduction split and LOP days;
  Scorecard drops the balance columns.
- Calculation rules version 10 (draft months recalculate once after the update).

## 1.8.0 — 2026-11-19 — whole-app review: downloads, CSVs, review queue, corrections
Owner: "go through the whole app, see what can be improved … also the excel downloads, the csv downloads, how we can
add value / how the csv can be improved for every export … do all, check all".

**CSV (every table — one standard)**
- *CSV* asks **Columns shown** or **All columns** when columns are hidden; rows are always the ones on screen (filter,
  search, sort — now in the on-screen order).
- Employee columns become two: **Employee No** and **Name** (sortable / VLOOKUP-able in Excel); numbers are raw
  (`0.5`, `186.6333` — unit in the header, no "d" / "h"); dates ISO (`2026-10-01`, `2026-10-01 11:15`); lists joined
  with `; `; "—" becomes blank; no badges, icons or initials. Group / Category / Location always travel along.
- Text that Excel would run as a formula (`=`, `+`, `-`, `@` …) is neutralised. File name
  `hsco-<table>-<month>-<yyyymmdd-hhmm>.csv`, UTF-8 with BOM (opens correctly in Excel).
- Per page: heatmap exports a status per day (P, WFH, Leave, Holiday …); punch exceptions export issues with the
  minutes late, In and Out as separate columns, and "corrected in the app"; review queue exports the message and
  the review note; employees export the working pattern in words; locations export every person at a place, not
  the first five.

**Payroll Excel**
- New first sheet **Contents**: month, status (DRAFT / FINAL), key totals (deduction days, LOP, salary deduction,
  open exceptions, corrections, balances not set) and every sheet with one line on what it is for; coloured tabs
  (payroll / exceptions / detail).
- New sheet **Payroll Input**: only the people payroll must act on (leave deduction, LOP or salary deduction), linked
  to the payroll sheet by formula, with totals.
- Every sheet: Employee No + Name + Group + **Category**, frozen headers and filters, real dates (`dd-mmm-yyyy`),
  print set-up (landscape, fit to width, repeated header row, "Page n of m" footer with the month and status).
- Leave balances that were never imported say **not set** (grey) instead of blank; the deduction column has a note
  with the rule. Flags sheet lists open items first. Daily detail says *Working day / Weekly off / Holiday — name*.
- Punches & locations workbook: same finish, biometric punches labelled *Biometric*, a **By person** sheet with
  Group / Category / Location.

**Review queue**
- **Waive** on *Hours shortfall → leave deduction*: a partner waived the hours deduction for the month (reason
  required). Saved as the month correction *Hours deduction waived* (audited, undo on the employee page); the flag
  becomes an info note; the Excel shows **Waived** in *Exempt (hours)* and its formula gives 0 for the hours part
  (a WFH-over-limit deduction still applies). Calculation rules version 9.
- The *Mark reviewed* drawer says plainly that reviewing changes no figure (use Approve WFH, Waive or a correction).
- On screens narrower than 1500 px the type list sits above the table (as chips), so the detail text is never
  hidden behind the buttons; the buttons are shorter (*Reviewed*, *Waive*).

**Corrections**
- Day correction: the status lists are grouped by meaning (Present / Leave / Comp-off / Absent / Loss of pay / Off)
  and say what each code means. If the month has fixed figures (e.g. *Absent days* set by hand), a warning says they
  still override what the days add up to — also in the message after saving.

**Elsewhere**
- Overview: a banner when leave opening balances are missing (with the template link) — balances, salary deduction
  and leave liability depend on them.
- Numbers drop trailing zeros everywhere (`0.5 d`, `34.5`, footers `90.5`); "1 day" / "2 days".
- Excel download links show **Preparing…** while the workbook is built.
- Printing a page prints the table only, with a header line: firm, month (Draft / Final), printed when and by whom.
- Employees: chip **Not in <latest month>** (active in the master, missing from that month's attendance).
- Rules & calendars → Holiday calendars: chips to jump to a list (count for this year), long years start collapsed,
  each year shows the next holiday. *Save rules* stays visible at the bottom while scrolling.
- Audit log details are readable (lists joined, no `\u2014` escapes); import history shows file types by name;
  punch exceptions show "Late > 1 h · 1 h 15 m"; employee search lists employee-number matches first.
- Accessibility: every drawer close button is labelled; the faintest text colour has more contrast.

**Import templates**
- Drop-downs for known values (groups, categories, locations, weekly-off patterns, Yes/No, calendars — other values
  can still be typed), frozen header with filters, date columns formatted `dd-mm-yyyy`, Instructions as the second
  sheet. Employee master writes **No** for not-exempt (never blank). Holiday template has worked examples.
- Leave opening template is pre-filled with *As Of* = the 1st of the latest month. **Fix:** rows with no balance
  are skipped and a blank balance cell no longer clears a stored balance (previously a blank row overwrote it).

## 1.7.5 — 2026-11-19 — approve extra WFH from the review queue
Owner: "in some instances more than 2 days WFH is also allowed, on manager / partner discretion, but we won't get that
data from the records … by default it will be deducted in the system but make provision that the user can override it
… the generated Excel is produced as per the updated data in the app".
- **Review queue → WFH above monthly limit → Approve WFH:** enter the extra WFH days approved (pre-filled with the
  days over the limit) and who approved it (required). Only extra days beyond the approved ones are deducted (½ day
  each); the month is recalculated, the flag is marked reviewed with the note ("Extra WFH approved: 1 day(s) —
  Approved by partner"), the change is audit-logged. *Edit WFH approval* changes it; 0 removes it (deduction back).
- Stored as the month correction **Extra WFH approved (days)** — also on the employee page (Corrections); the day
  notes say which WFH days were approved, the flag and remark show the approval.
- **Excel** (always built from the app at the moment of download): the deduction column shows the new figure, its
  formula allows for the approved days (`CEILING(MAX(0, WFH − 2 − approved), 1) × 0.5`), the *Corrections* sheet lists
  the approval with the reason, who and when.
- Calculation rules version 8 (draft months recalculate once after the update).

## 1.7.4 — 2026-11-19 — WFH on a Saturday the office is closed: listed, not counted
Owner: "all the branches are open only on the 1st Saturday of every month, so if someone has all Saturdays working,
they are by default gonna have to work from home, so such instances shall be counted as exceptions".
- New setting *Saturdays the office is open* (Rules → Work from home; default **1** = the 1st Saturday; blank = every
  Saturday). WFH on a working Saturday the office is closed is still shown as WFH, with the note "Work from home on a
  Saturday the office is closed — not counted towards the WFH limit", and is **not counted** towards the 2-day limit
  or the ½-day deduction (`office_closed_wfh_days` per month).
- Punch exceptions: new type *WFH — office closed (Saturday)* (+ column in *By employee* and the Excel sheet);
  Reconciliation explains these days as an app rule.
- October 2026: HS016 worked from home on 10, 17, 24 and 31 Oct (closed Saturdays) — 6 WFH days → 2, the 2-day WFH
  deduction no longer applies. Over the limit now: HS179 (1 day), HS195 (½ day).
- Calculation rules version 7: draft months recalculate once after the update.

## 1.7.3 — 2026-11-19 — the intermittent CI failure found and fixed (test only)
`tests/e2e/test_update_flow.py` failed now and then (builds 17 and 21; reproduced here on a second run): after a
successful update the page reloads itself and shows "Updated to v…" once (remembered in the browser); when that
reload won the race, the test's own reload found the toast already shown and timed out. The test now clears that
memory before its reload. No app change.

## 1.7.2 — 2026-11-19 — release of the 1.7.1 fixes; CI names failing tests
The GitHub build of 1.7.1 (run 21) failed in the test step although the same commit passes in a clean checkout here
(136 passed, 13 real-data tests skipped) — as once before (build-17). The build log needs a login, so the workflow now
writes a JUnit report and, on failure, turns each failed test into a GitHub annotation (`scripts/ci_annotate.py`,
stdlib only) — readable on the run page and through the public API. No change to the app beyond 1.7.1.

## 1.7.1 — 2026-11-19 — categories: fixes from an independent review
- **A holiday list not loaded for a year is skipped** (next list in the chain, finally greytHR's own holiday marks).
  Before, e.g. January 2027 before the 2027 lists were uploaded would have made 1-Jan and 26-Jan working days —
  "absent" for everyone. The month stores which list each person used (`calendar_from`).
- **A shared calendar is never rewritten by a category's list:** when the category points at the default calendar or
  one used by another category / employee, the upload gives the category a list of its own (and says so).
- **Replacing a year only touches the span the file covers** (a list split over two files no longer wipes the first
  half) and a file of optional holidays only never removes fixed ones.
- **File names:** only "HSCO (…)" or an existing category's name counts — "(1)" / "(final)" no longer create a category.
- **Older files:** a master whose *Category* column holds groups (Partner, SS …) imports them as the group; *MUSTER*
  in a master now means "follow the category" (older templates wrote it for everyone; a warning says how many);
  a category report needs a real employee-number column (a holiday list with Location / Category columns could
  otherwise be taken for one); the category report accepts joining dates etc.; a blank additional category in
  greytHR's report clears it; employee numbers without digits are accepted again (only spaced / long text is a
  footer).
- **Employee page:** a category can be cleared (an empty field was ignored).
- **Rename / delete a category** updates targeted holidays (renamed; dropped when only for that category); the delete
  button shows only when nobody — also leavers — has the category.
- **Holiday-list notes:** a list for one location used by people elsewhere is pointed out (the CDTIPL Boutique list
  is for Delhi; 2 of its 3 people are in Mumbai); a new calendar nobody uses says so.
- *Check these dates* counts people under the list they actually use (articles under HSCO (Mum)).
- "Restricted Holiday" / "Optional Holiday" / "Public Holiday" values are understood; the payroll Category column is
  formula-safe; pasted lists understand a weekday after the date and lines without a year.
- Fixed an old importer bug: the check for status words containing "half" (e.g. "Half Day Present") never matched.

## 1.7.0 — 2026-11-19 — employee categories: holiday lists and working patterns per category
Owner: "as every employee is assigned a group, in the same manner they have a category as well … in the app throughout
(also manually editable) … the targeted holidays are targeted to those categories, the calendar and working pattern will
also change as per their category … the holiday list is going to change every where (dates and days both)".
- **Category for every employee** (+ an *additional category*, e.g. Article + HSCO (Mum)): greytHR's *Employee Category
  Report* is recognised on the Import page (96 employees, 8 categories), or set on the employee's page.
- **Per category: holiday list, weekly offs, hours per day** (Rules & calendars → *Categories*). An employee follows
  their category, then their additional category, unless their own page says otherwise ("Follow category" choices
  show what the category gives). Existing employees with the old default pattern now follow their category (one-time
  migration; categories start "not set", so figures only change once a category list / pattern applies).
- **Holiday lists per category:** greytHR's *Holiday List Importer* files (Holiday Date, Description, Is Optional,
  Location, Category) go to that category's own list; a list without a Category column takes it from the file name
  ("… HSCO (Carlyle) 2026.xlsx"); names are matched loosely ("HSCO (CDTIPL Boutique)" = "HSCO (CDTIPL) Boutique",
  "MDS" = "HSCO (MDS)"). **Lists change every year:** a full year (5+ holidays) replaces that year of the list — moved
  dates are removed — with a summary (added / changed / removed). A **Day column is checked** against the date; a wrong
  year is corrected when the weekday fits the list's year (the printed Mum list had 1-May, 15-Aug, 25-Dec as 2025).
  **Paste a list** into any calendar (e.g. copied from the New Delhi PDF). Category lists are never the default.
- **Optional holidays** ("Is Optional: Optional"): a working day unless greytHR marks the person's day H (taken).
- **Targeted holidays by category** (one-off holidays; also the *For Categories* column in a holiday list).
- **Check these dates** (Categories tab): days where a category's list and greytHR disagree for most of its people —
  October: 2-Oct for HSCO (Carlyle) (their list has Gandhi Jayanti; greytHR shows a working day for 12 of 14).
- **Everywhere:** Employees (column, filter "No category", pattern with its source ✎), employee page and month header,
  payroll sheet column, Overview *By group & category*, Insights scorecard / heatmap columns and *Categories
  compared* (+ chart), Punch exceptions, Excel (payroll column *Category*, Board Summary by category, Scorecard,
  *Categories Compared* sheet, templates with Category / Is Optional / Day / For Categories).
- **Fixes found on the way:** a report's footer row ("Total number of records : 101") was created as an employee by
  the employee-list imports — employee numbers must now look like one (≤ 20 characters, no spaces, a digit); the
  category report's "Additional Category" column would have overwritten every employee's *group* ("category" is no
  longer a group synonym); holiday lists were filed by Location (all Mumbai lists merged) and the first imported
  list became everyone's default calendar.
- Calculation rules version 6: draft months recalculate once after the update.

## 1.6.8 — 2026-11-18 — documentation
BUSINESS_RULES and USER_GUIDE: "exempt from deduction" now says it covers the hours-shortfall deduction only (WFH over
the limit is deducted unless the group is in *Groups not deducted for WFH*). No code change.

## 1.6.7 — 2026-11-18 — Punch exceptions: missing / incorrect punches, regularisations, WFH … day by day
Owner: "they also want to see incorrect / missing punches from employees, also more such data like regularisations,
wfh etc".
- **Punch exceptions** (sidebar, every role): one row per employee-day with all its issues — *Missing punch*
  (one punch / in without out), *Present, no punch*, *In/out changed (no matching punch)* (times edited in greytHR),
  *Rejected sign-in*, *Phone sign-in tagged 'Office'*, *Regularisation request* (permission punch, with its reason),
  *WFH*, *WFH over the limit* (the 3rd, 4th … WFH day), *WFH on a day off*, *Late > 1 h* (minutes), *Early exit*,
  *Short day*, *Absent / LOP*, *Worked on a day off* — with in/out, hours, every punch, reason / remark, greytHR
  status and notes. Filter chips with counts, search / filter / sort / group / columns / CSV; KPIs for punch issues,
  regularisations and WFH. *By employee* tab: counts per person and type (+ WFH deduction), with totals.
- Clicking a row opens that employee's month **on that day** (punches, places, correction form): new `?day=` link.
- Payroll Excel: new sheets *Punch Exceptions* (day by day) and *Exceptions by Employee*.
- Built from the stored day detail, so it always agrees with the payroll figures and corrections; partners on
  automatic attendance are not checked for punches. October 2026: 157 days with missing / incorrect punches
  (44 people), 162 regularisations (22 requests + 140 changed times), 53 WFH days (7 over the limit, 19 on days off).

**Full review of v1.6.2–1.6.6 (independent code review + all tests + browser crawl of every page on real data) — fixes:**
- *WFH on a day of full leave / absence is not a WFH day* (it was charged on top of the leave). Counted as
  `leaveday_wfh_days`, noted on the day, listed as *WFH on a leave / absent day* in Punch exceptions. October: HS045
  27-Oct (comp-off all day in greytHR, yet 9.8 h of WFH sign-ins) — HR should check that day.
- *Payroll Excel for older months:* the WFH term is added only to rows calculated under the WFH-deduction rules, at the
  rate actually charged — months finalised before v1.6.5 / v1.6.6 now match the app and their own ledger columns.
- *Flags:* "Hours shortfall → leave deduction" now follows the hours part only (was raised for WFH-only deductions and,
  wrongly, for hours-exempt people, hiding "short but exempt"). Overview KPI reads "people with a leave deduction".
- *Manual deduction corrections* are reported as such in the remark ("set manually; calculated 1"), the flags and the
  day notes (they kept showing the calculated amount).
- *swipes ÷ 2 method:* no "WFH day n" notes (there is no nth day in that method).
- *Heatmap:* the per-day footer is filled when the page opens (was blank until a legend click).
- *Targeted holidays:* only the holiday's month and later draft months are recalculated (was every draft month); a
  holiday in a finalised month says it doesn't change that month; people serving notice can be chosen and are
  counted; in the holiday-list import a name shared by several employees is reported instead of picking one.
- *Wording:* "Exempt from hours deduction" badge; the employee-master template explains that the exemption is for the
  hours shortfall only; the ledger's WFH line shows the rate the month was charged at.
- Calculation rules version 5: draft months recalculate once after the update.

## 1.6.6 — 2026-11-18 — Article, SS and Trainee are also deducted for WFH over the limit
Owner: "yes they shall also lose half day".
- The ½-day-per-extra-WFH-day deduction now applies to everyone except the groups in the new setting **Groups not
  deducted for WFH** (default: Partner) and a month exception. Being exempt from the *hours* deduction (employee
  master flag, or groups Partner/SS/Article/Trainee) no longer exempts from the WFH deduction.
- Settings: "Groups never deducted" is now labelled *for hours shortfall*; the WFH section has its own group list.
- Payroll Excel: the WFH part sits outside the hours exemption (`IF(U="Yes",0,hours) + WFH`); rows of people not
  deducted for WFH have no WFH term. Column U is labelled *Exempt (hours)*.
- October 2026 figures unchanged (the three people over the limit are BSS/Offshore). Draft months recalculate after
  the update (`RULES_VERSION` 4).

## 1.6.5 — 2026-11-18 — half a day of leave per WFH day over the limit
Owner: "more than 2 wfh, then we have to deduct half day for every additional wfh (more than 2 in a month)".
- **Deduction:** each WFH day above the monthly limit (2) takes **½ day of leave** (Settings → Rules → Work from home →
  *Leave deducted per WFH day over the limit*, 0 = flag only). It is added to the hours-shortfall deduction:
  `deduction_days = shortfall part + WFH part`, both stored (`shortfall_deduction_days`, `wfh_deduction_days`,
  `wfh_excess_days`) and taken from the leave balance (ledger line *WFH over the limit*, Excel ledger column
  *WFH over-limit deduction*; salary when leave is exhausted, as before).
- WFH counts only on the person's own working days (v1.6.4); the 3rd, 4th … WFH days carry a note; the flag says
  "6 WFH days (limit 2) → 2 day(s) deducted from leave"; the remark splits the deduction.
- Employees *exempt from deduction* (employee master, exempt groups — default Partner, SS, Article, Trainee — or a
  month exception) are flagged but not deducted. A month correction of *deduction days* still overrides the total.
- Payroll Excel: the deduction column formula adds `CEILING(MAX(0, WFH − 2), 1) × 0.5` (live: edit column J).
- October 2026 (real data): HS016 6 WFH → 2 days, HS179 4 → 1 day, HS195 3 → ½ day. HR's manual sheet did not
  deduct these; Reconciliation labels them *App rule*.
- Draft months are recalculated automatically after the update (`RULES_VERSION` 3); finalised months never change.

## 1.6.4 — 2026-11-18 — WFH only on working days; targeted holidays; no stale JS/CSS after updates
Owner: "employees working from home on their weekly offs, holidays, those wfh shall not be counted as wfh; these weekly
offs and holidays will differ from person to person, in the future we are going to have targeted holidays as well".
- **WFH counts only on the person's own working days** — decided by their weekly-off pattern, their holiday calendar,
  targeted holidays and any day correction. A WFH sign-in on their weekly off / holiday is off-day work (hours,
  comp-off as before), not WFH; the day carries a note; `offday_wfh_days` is stored per month. October 2026: 18 such
  days (17 people); HS020, HS045 and HS093 are no longer over the 2-day limit (3 people over instead of 6).
- **Targeted holidays** (Rules & calendars → Holiday calendars → *Targeted holidays*): a holiday for chosen
  locations and/or groups (both = people matching both) plus named employees, on top of each person's calendar; live
  "applies to N people" preview, employee picker, list with who it covers, audit-logged, recalculates draft months.
  Holiday-list import: optional columns *For Locations*, *For Groups*, *For Employees* (numbers or exact names) make a
  row a targeted holiday; the template has them. A targeted holiday on someone's weekly off stays a weekly off.
- **Reconciliation:** differences caused only by this WFH rule are labelled *App rule* with the reason; the KPI says
  how many employees differ only by an app rule (October: 74 identical + 17 rule-only of 97).
- **Rule changes recalculate draft months automatically** once after an update (`RULES_VERSION`); finalised months
  never change.
- **Fix — features not appearing after an update:** the browser kept its cached `app.css`/`app.js`, so v1.6.3's Top N
  lists showed every row and the search/selector stacked. CSS, JS and icon URLs now carry a content fingerprint
  (`?v=…`), so every update is picked up on the next page load.

## 1.6.3 — 2026-11-18 — ranked lists for everyone; heatmap Total
Owner: "the data should be for all employees … show top 5, 10 etc and also a search … employee name wise"; "in the
attendance heatmap … one more column 'total' … based on the user selected filters".
- **Overview ranked lists** (late, regularisations, missing punches, absence, WFH over limit, hours shortfall, excess
  hours, comp-offs) now hold **every** employee who qualifies (before: first 8). Each list has **Top 5 / 10 / 20 / All**
  (the choice applies to all lists and is remembered in the browser) and a **search by name or employee no.**; the rank
  shown is always the real rank; footer "10 of 57 people".
- **Insights → Attendance heatmap:** new **Total** column = days in the states highlighted in the legend (e.g. Late +
  WFH; all marked days when nothing is highlighted), sortable; a footer row totals the people currently shown (search /
  filter / group) for Pres., Late, Abs., Leave and Total, and counts each day's highlighted cells.
- Fix: hovering a heatmap row no longer blanks its coloured cells.

## 1.6.2 — 2026-11-18 — place names only from the built-in map
Owner: "remove Locations from Rules & calendars, since we are using locations from the package".
- *Settings → Rules & calendars → Locations* tab removed (named places / geofences, suggested places, *Name it*). Every
  sign-in is named from the built-in offline map of India — no setup.
- With it went the check that needed named offices: *Tagged 'Office' but not at an office* (`OFF_SITE_OFFICE`), the
  Locations page's office-check column and chip, and the office-check columns in the Excel downloads. The Locations KPI
  is now *Tagged 'Office' from a phone*. The shared-phone check (`SHARED_DEVICE`) stays.
- Places that had a name typed by an admin are renamed once from the map (`geo.NAMES_VERSION` 3; draft months
  recalculated in the background). The old `geofences` table is left untouched in the database (nothing deleted).

## 1.6.1 — 2026-11-18 — data safety; exports show every correction and review
**Exports** are always built at the moment of download from the app's current figures — every day correction, month
adjustment, setting and review is already in them. New: the *Flags* sheet shows each exception's review status,
reviewer, date and note; a new *Corrections* sheet lists every day and month correction with what changed, the reason,
who and when; the payroll sheet's footer says so.

**Data safety**
- *Automatic daily backup by the app itself* (works on every install, with or without the server's scheduled task):
  an online SQLite snapshot checked with `PRAGMA integrity_check` before it is kept; the last 14 days in full, then one
  per month for 2 years. The encryption key (`secret.key`, needed for two-step sign-in) is copied next to the backups.
- *Settings → Security & system → Backups & data safety:* start-up health check, last backup, key copy, the backups,
  **Back up now**. Restore: stop the app, `python -m app.cli restore <file>` (the current database is kept as a
  safety copy; a backup that fails its check is refused).
- *Updates:* the supervisor now refuses any package that would replace `data`, `.venv`, `.git`, `certs`, `backups`
  or the data folder itself (in addition to the download check); the pre-update backup is verified and the update is
  cancelled — code untouched — if it isn't sound; pre-update backups are pruned to the last 10.
- SQLite commits are fully synchronous (`synchronous=FULL`): a confirmed save survives a power cut.

## 1.6.0 — 2026-11-18 — punch locations in Excel; HTML board pack removed
- **Punches & locations workbook** (`/exports/<month>/locations.xlsx`): every punch of the month — office biometric
  and mobile — with time, punch type, tag, **place name**, the employee's remark, office check, permission reason,
  phone, status and coordinates; plus *Places* and *By person* sheets. Available for any month with punches,
  including one not calculated yet. Download it from Locations (*Download Excel*), Downloads, or a not-calculated
  month's page.
- Payroll Excel → *Daily Detail* gains **Places** (each punch: time · place · remark) next to the tag.
- Employee page: **Sign-ins & places** button opens Locations filtered to that person.
- **HTML board pack removed** on the owner's decision — the app (Overview, Insights, Locations, drill-downs) does the
  job better. Its route, generator, template, buttons and tests are gone; old audit entries still read "Downloaded
  board pack (old)".
- Why punch places were not visible: the October swipe export has no GPS coordinates; the November
  *Employee Swipe Details* export (with coordinates) has to be imported for place names to appear.

## 1.5.2 — 2026-11-18 — Bradford factor removed
- Removed on the owner's request: the Bradford factor (S² × D), its bands chart, warning counts and every column/label
  in Insights, the employee Scorecard, Excel and the board pack.
- Absence is now shown as plain numbers: unplanned absence (absent + loss of pay) this month, and days + separate
  spells over the last 12 months. Insights → *Absence* lists the most unplanned absence this month and over 12 months.
- Attention score: its absence part (25 points) is now unplanned-absence days in the last 12 months (10 days or more =
  the full 25); the other parts are unchanged. Groups compared show absence days (12 m) instead of average Bradford.

## 1.5.1 — 2026-11-18 — firm logo
- **Settings → Security & system → Logo:** an admin uploads the firm's logo (SVG best; PNG/JPEG/WebP; ≤ 1 MB). It is
  stored with the data in `DATA_DIR/branding` — never in the code or the public repository — and shown in the
  sidebar, on the sign-in pages (desktop and phone), as the browser-tab icon (the logo's left mark, e.g. the red
  "HSCo" block) and in the board pack header (on a white backing; embedded so the file still works offline).
- SVGs are sanitised: shapes, gradients, clip paths and text only; scripts, event handlers, external links,
  embedded documents/images and entity declarations are refused. The logo is served with a sandboxing CSP.
- The firm's logo is pre-installed on this PC's installation and the local development data.
- Not in Excel: embedding images in .xlsx needs an extra library (Pillow) that isn't part of the install.

## 1.5.0 — 2026-11-18 — sign-ins with coordinates: place names, location checks, Locations page
Built and tested on greytHR's newer *Employee Swipe Details* export (November 2026, with GPS).
- **Importer:** the new 17-column swipe export is recognised (it was being mistaken for a muster: its approval
  "Status" passed as an attendance status and the "Swipe Date" timestamp as a date — both value checks are now
  strict). Longitude/Latitude are read in any column order (and swapped back if labelled the wrong way round). New
  per-punch fields are kept: the employee's remark, permission reason, approval status, phone model and phone id
  ("Signed In/Out By" no longer passes as an IN/OUT direction).
- **Database:** new swipe columns; existing databases are upgraded in place at start-up (`add_missing_columns` —
  additive only).
- **Place names** for every sign-in with GPS (offline gazetteer; named places first) — 445 points named in 0.3 s.
- **Location checks** (new flags): *Tagged 'Office' but not at an office* (once offices are named; 150 m GPS slack)
  and *Phone used to sign in for several people* (buddy-punching risk). Rejected sign-ins are ignored by the
  calculation and noted on the day.
- **Suggested places** (Settings → Locations): busiest unnamed spots with their usual tag, the remarks typed there,
  the people, a suggested name and type and a fitting radius — "Name it" fills the form. Offices are suggested as
  "Mumbai office" / "Delhi office" from the Locations list; a spot only one person tags "Office" is not offered as
  an office ("probably not an office"); one-off remarks and times typed as remarks don't become names.
- **Locations page** (new): every mobile sign-in with place, remark, phone, office check; chips (Office-but-
  elsewhere, client, WFH, on duty, permission, shared phone, no GPS, rejected); by-place and by-person tables; works
  for a month that has punches but no muster yet.
- **Month not calculated yet:** overview, payroll sheet, Insights and reconciliation for such a month (e.g. the
  month in progress) now say so and show what is imported and the sign-ins so far — instead of zeros, misleading
  "vs last month" changes and download buttons that led nowhere.
- Employee day view, board pack and Excel ("Sign-ins & Places", "Places" sheets; board-pack *Locations* tab) show
  places with remarks. Review queue loads faster (no day detail).

## 1.4.1 — 2026-11-17 — full re-test: speed, safety and the review's fixes
Tested end to end again: every page crawled as admin and as viewer (no errors), a fresh install importing the real
exports in a browser (2.8 s for all five), awkward uploads, a synthetic firm 3× the size with 12 months of history,
two people importing at once while others browse, and an independent code review.

**Faster** (300 people × 12 months; before → after): overview 2.3 s → 0.5 s · Insights first load 4.9 s → 0.7 s ·
an employee page after a correction 4.7 s → 0.14 s · Settings 1.4 s → 0.5 s · board pack 4.7 s → 0.8 s ·
Excel 8.2 s → 4.3 s · muster + swipes upload 15–22 s → 5.5–8.4 s · one month's calculation 1.2 s → 0.75 s.
How: results store a compact per-person month summary (`attendance_stats`), so history, trends and Bradford factors
never decode the day-by-day detail; lists that don't need day detail skip it; rows are inserted in bulk; employees
and the place-name cache are loaded once per import; place lookups search a 3 km window first; an upload is
recalculated once for all its files; the unnamed-places list is grouped in the database; Excel borders are registered
once; shift texts are parsed once.

**Safer**
- A small file no longer wipes a month: a file covering fewer than 80 % of the people already in that month (e.g. a
  correction for one person) replaces only those people's days/punches and says so; a full export still replaces
  the month.
- Files dated more than a month ahead of today are refused ("often a wrong year") instead of creating a phantom
  month that would become everyone's default view. Admins can now **delete a mistaken draft month** (Payroll leave
  sheet → bin icon; reason and typing the month name required; audit-logged; later months recalculated).
- Importing an earlier month recalculates every later draft month (leave and comp-off balances carry forward).
- Recalculations commit month by month, and the start-up maintenance (gazetteer index, one-time place renaming,
  summary backfill) runs in a background thread with short transactions — measured: 50k swipes renamed and 12
  months recalculated in the background with no failed request and a 0.3 s median response meanwhile.
- The file type is decided by content, not extension (a .xls saved as .xlsx now opens).

**Fixed (independent review)**
- Attention score treated 0 % on-time / 0 % hours as 100 % — the worst cases scored best. Same falsy-zero colouring in
  Insights and the board pack.
- Remembered layouts store column index + header and are checked on replay (moved/duplicate/blank headers or a
  missing required column → recognised afresh or sent for review, never imported blindly).
- Several unsure sheets in one workbook can each be mapped (the upload is kept until all are done).
- The month of a day-level file comes from its dates; a title month is used only without dates (and a disagreeing
  title is reported). "from … to …" wins over a bare month name; print/run dates are ignored.
- Numeric employee codes (e.g. 50123) are no longer taken for Excel dates.
- Recognition caches are per thread (two simultaneous uploads can't interfere).
- Joining/leaving lists apply the Date of Leaving (marks the person inactive).
- Status words: "Half Day Leave/CL" → leave + present (not absent), "Half Day Absent" → A/P, "P(HD)", "PL (HD)";
  short codes are kept exactly as written so admins can map their own (PH, AB…).
- `[h]:mm` durations over 24 h and "9.5"-style decimals are read correctly; warnings quote real spreadsheet rows.
- The place-name upgrade no longer holds the write lock, skips finalised months and never calls the online service.
- Board-pack data is fully escaped inside its script; imported text can't become an Excel formula.
- Small: "1 rows", missing values show "—", bare `/periods` opens the latest month, negative tenure hidden.

## 1.4.0 — 2026-11-17 — universal importer, automatic place names, Insights, new board pack
- **Universal importer** (`app/importers/parsers.py` rewritten): reports are recognised by *meaning*, not by exact
  layout. Each report type is described by fields with synonyms; headers are matched exactly, by whole words or fuzzily,
  in any order, on any of the first 30 rows; the values under each column are checked (dates must be dates, IDs look
  like IDs, coordinates are in range) and a required column with an unhelpful header is inferred from its values.
  Values are normalised: dates in any common format or Excel serials, times with or without a date (night shifts
  crossing midnight), hours as `08 : 29` / `8:29` / `8.5` / `8h 29m` (or computed from in/out), status as codes or
  words (`Present`, `Week Off`, `Half Day`, `PL/P`…) in one column or two session columns, swipes with one date-time
  column or separate date + time (+ IN/OUT direction), coordinates in one cell or two columns. Detection of the
  real exports is 40× faster (≈ 0.3 s instead of ≈ 11 s).
- **Map columns once, remembered forever:** a sheet recognised with low confidence (or a file nothing matches) is *not*
  imported blindly — the result says "not imported yet · Map columns". The mapping screen pre-fills its guesses
  (from headers and values), shows a live preview with the chosen columns highlighted, refuses missing required
  fields or one column used twice, and imports. "Remember this layout" stores it (settings `import_layouts`, by header
  signature) so the next file like it imports automatically; remembered layouts are listed (and can be forgotten) on
  Import files. Each import result lists the columns used ("Employee number ← 'Emp Code'").
- **Location names straight from coordinates, offline:** bundled GeoNames gazetteer of 566,055 Indian places (towns,
  villages, neighbourhoods, localities, stations, landmarks) with district and state, indexed on first start into
  `DATA_DIR/geo` (≈ 4 s, background). Names like "Andheri East, Mumbai Suburban, Maharashtra", "near Thane,
  Maharashtra (1.3 km)" or "Girgaum, Mumbai, Maharashtra · by Marine Lines". Nothing leaves the server. Swipes named by
  the older city list are renamed once automatically and draft months recalculated.
- **Insights page** (new sidebar item) and per-employee **Scorecard** tab: unplanned absence rate, Bradford factor
  (rolling 12 months, bands), on-time arrivals, hours vs required, overtime/shortfall, long days, WFH share,
  regularisation and missing-punch rates, leave used this FY, leave & comp-off liability, attrition (12 months),
  average tenure, and a 0–100 **attention score** with its main reasons. Tabs: scorecard (full table toolkit),
  employee × day **attendance heatmap** with legend highlighting, arrivals heatmap (weekday × half hour) and working-day
  length histogram, Bradford list & bands, groups compared, trend. The employee page compares the person with their
  group and the firm. Excel gains *Scorecard* and *Groups Compared* sheets.
- **Board pack rebuilt:** same look and the same table toolkit as the app, fully offline in one file (stylesheet, font,
  icons, Chart.js, toolkit inlined; no network requests). Tabs: Overview (KPIs, daily attendance, needs-attention list
  that jumps to the exceptions, charts, top lists), Payroll leave sheet (chips, search, filters, multi-sort, group-by,
  columns, views, CSV, live totals), Scorecard, Attendance heatmap, Exceptions, Absence & hours, Groups, People, Trend.
  Clicking any person opens a drill-down with KPIs, calendar with multi-select legend filters, flags, attention
  breakdown, comparison with group and firm, and a sortable/filterable day-by-day table; ← → step through the people in
  the order of the table you came from; Esc closes. Print / PDF prints every section.

## 1.3.1 — 2026-11-17
- **Review queue bulk review:** a checkbox on every row and a select-all box in the header (selects only the rows the
  current filters show); clicking a row toggles it. A floating bar shows "N selected · Mark reviewed · Re-open · Clear";
  one note is saved on every item. API: `POST /flags/review` accepts `items: [{emp_no, code}]` (unknown items ignored).
- **Review queue for one employee:** `/flags?emp=HS055`, with a "Showing only … · Show everyone" banner. The Flags card on
  an employee's page links to it ("Review queue →"), and each flag line opens the queue on that flag for that person.
- **Calendar legend filters:** click one or more legend items (Absent, Leave, Comp-off, Holiday, Late, WFH, Missing
  punch, Regularised, Worked off-day, Corrected) to show only matching days (a day matches if it has any selected mark);
  each item shows its count and is disabled when it never occurs that month; "Show all days" resets.
- Fixed small scroll arrows that appeared next to tab bars.

## 1.3.0 — 2026-11-17 — sorting & filtering everywhere
- New table toolkit (`app/static/table.js`) on every data table (payroll sheet, employees, review queue, import
  history, audit log, reconciliation, groups, an employee's day-by-day):
  search · typed **filters** shown as removable chips (text: contains / not / is / empty; numbers: ≥ ≤ > < = ≠ between;
  dates: on / before / after / between; lists: tick-boxes with counts) · **multi-level sort** (click a header; Shift-click
  adds a level; or the Sort menu) with natural ID order · **group by** with collapsible groups, counts and subtotals ·
  **columns** show/hide (remembered per page) · **saved views** (reusable across months) · **shareable link** (state in
  the URL) · **CSV export** of exactly what is shown · "Showing X of Y" and totals that follow the filters.
- Quick-filter chips kept and combined with the toolkit; new day chips on the employee page (Working days, Late,
  Missing punch, Regularised, WFH, Absent/LOP, Leave/comp-off, Worked off-day, Corrected) and a Late (min) column.
- Review queue: separate Group / Severity / Exception / Status columns; severity sorts Critical → High → Medium → Info.
- Reconciliation: one row per difference with a Difference column (no merged cells, so it filters and sorts).
- Audit log: server-side filters (search, person, type, date range) with paging of 200.

## 1.2.1 — 2026-11-17
- Sidebar shows the running version and build (e.g. "v1.2.1 · build 2") so anyone can tell which version a server runs.
- Release notes in the update dialog no longer include commit trailers.
- First release delivered to an installed server through the full GitHub Actions → in-app update path.

## 1.2.0 — 2026-11-17 — automatic updates (GitHub Actions → in-app update with progress)
- **CI/CD** (`.github/workflows/release.yml`): every push to `main` runs the full test suite on Windows; when green
  it builds `hsco_emp_app-v<version>-build<n>.zip` + `.sha256` (`scripts/build_release.py`) and publishes GitHub
  Release `build-<n>`. A red build never reaches servers.
- **In-app updates** (`app/updater.py`): installed servers check the releases API on start and every 10 minutes
  (Settings → Updates; can be switched off). Admins see a banner → *What's new* / *Update now* → dialog with a live
  download progress bar and steps (Download, Verify checksum, Prepare, Back up / install / restart, Done). Other
  roles see that an update is available.
- **Supervisor** (`run_server.py`, stdlib only) runs the web server (`app/serve.py`) as a child, applies staged
  updates (DB backup, code swap, `pip install` if requirements changed), health-checks the new build and **rolls
  back automatically** if it does not start. Results in `DATA_DIR/updates/last_result.json`, shown in the app.
  The child exits if the supervisor is stopped, so no orphaned server keeps the port.
- Safety: SHA-256 verification, package validation (no `..`/absolute paths, no `data/`, required files, matching
  build), only admins can install, every check/install audit-logged, source checkouts (`.git`) never self-update.
- `/healthz` now reports version, build and commit. Version lives in `app/__init__.py`.
- Tests: 77 (new: updater unit tests, supervisor apply/rollback, live supervisor watchdog, and a full browser test of
  banner → progress → restart → new build → broken build rolled back).

## 1.1.0 — 2026-11-17 — UI/UX redesign + root-cause fix for "database is locked"
**Redesign** (owner: "the UI and UX can be much better, look better and be easier to use")
- New design system: Inter typeface and Lucide icons (both vendored, offline), calm neutral palette with one accent,
  cards, badges, chips, tabs, side drawers, toasts, empty states; responsive down to phone width.
- App shell: icon sidebar with an open-exceptions badge, sticky top bar with **quick employee search** (press `/`,
  arrow keys + Enter), a single **month switcher** for every page, and a user menu.
- **Overview** replaces the long dashboard: a 5-step **month-end checklist** (Import, Review, Corrections,
  Finalise, Share), four headline numbers with **month-on-month change**, a "Needs attention" list, then tabs
  (Attendance, Punctuality, Work location, Hours, By group, People, Trend).
- **Review queue** replaces the flags list: grouped by type, open/reviewed/all, *Mark reviewed* with a note (one-click
  reasons) or *Mark all of this type reviewed*; progress drives the checklist. New table `flag_reviews`.
- **Payroll leave sheet**: totals strip, filter chips (Deduction, Loss of pay, Over WFH limit, Has flags, Corrected,
  Exempt), key/all-columns toggle, sticky name column, whole-row click, totals that follow the filter, re-open in a
  drawer with a reason.
- **Employee page**: header with previous/next employee (arrow keys), four headline numbers, tabs (Month, Day by day,
  Corrections, Leave & comp-off, History). **Click any calendar day** to see its punches and correct it in a side
  panel with quick actions (Mark absent / Paid leave / Half-day / Present).
- Import page: drag-and-drop with file preview and a per-month "imported so far" checklist. Settings in tabs with
  plain-language sections. Users managed in drawers. Audit log in plain English (raw code on hover).
  Split-screen sign-in. The board pack uses the same design with the font embedded.
- Persistent-late flag label is now "Often more than 1 h late".

**Fix — HTTP 500 "database is locked" (2FA confirm; seen again with quick search)**
- Root cause: the auth dependency was `async` and did blocking SQLite writes (session `last_seen`) on the event
  loop. When another request held the write lock, the loop blocked waiting for it, so that request could never
  commit: a deadlock until the 30 s busy timeout. The 1.0.1 fix (commit before response) reduced but did not remove it.
- Fix: all DB work runs in worker threads (`_load` via `anyio.to_thread`, sync endpoints; async endpoints only read
  the body then hand off), DB cleanup shielded from cancellation, security headers as pure ASGI middleware, and
  `last_seen` written at most once a minute.
- Proven by `tests/e2e/test_disconnect.py`: two overlapping signed-in requests on a live server hang on the old code
  and pass in about 1 s now; plus a client-disconnect test.

## 1.0.1 — 2026-11-17 — fix: HTTP 500 when entering the first 2FA code
- **Cause 1:** the DB session dependency committed *after* the response was sent, so the enrolment page still held
  SQLite's write lock when the browser posted the code → `database is locked`. Now `Depends(get_db, scope="function")`
  commits before responding; SQLite `busy_timeout` 30 s added as a backstop.
- **Cause 2:** flash messages are stored in a cookie; one contained an em dash, which is not Latin-1 → crash on the
  retry. Flash cookies are now URL-encoded.
- Regression tests added (66 total). Verified live in Chromium against the running server.

## 1.0.0 — 2026-11-17 — first complete version
**Analysis**
- All 5 reference workbooks (every sheet, formula, pivot) and the HR policy PDF analysed → `docs/DATA_ANALYSIS.md`.
  Found: unanchored VLOOKUP and `LEFT(…,3)` bugs in the manual MIS, greytHR Summary week-days wrong for many,
  per-employee weekly-off/holiday/hours exceptions, HS207 holiday-hours inconsistency, 8 h/day for HS138/HS192.

**Application**
- Importers with auto-detection: greytHR muster, swipe details, attendance summary (.xls), DOJ; manual MIS
  (reconciliation + master seeding); templates for employee master, holidays, leave opening balances.
- Engine: policy rules (8.5 h × days, ½ day per 4 h short, exempt groups/employees, off-day/holiday hours excluded,
  comp-off ≥ 5 h, WFH ≤ 2), weekly-off patterns incl. custom weekdays, holiday calendars, status mapping, half days.
- Leave ledger (FY Apr–Mar, 15 days pro-rata, absence/shortfall debits, salary deduction when exhausted, encashment
  at year end) and comp-off ledger.
- 25 flag types, board KPIs, charts, top lists, group table, people movement, trends, per-employee history.
- Manual entries: day corrections, month figure overrides, opening balances, employee master edits — reason mandatory,
  audit-logged, highlighted in Excel.
- Period finalise/lock and admin re-open with reason.
- Reconciliation vs manual MIS and vs greytHR summary.
- Excel workbook (11 sheets, live formulas) and standalone interactive HTML board pack with drill-down.
- Location names: geofences, offline GeoNames gazetteer, optional OSM (off).
- Security: argon2 passwords, lockout, server-side sessions, CSRF, CSP/HSTS, roles, mandatory 2FA with TOTP,
  passkeys/security keys (WebAuthn), email codes, recovery codes; audit log.
- Windows installer (venv, HTTPS cert, scheduled tasks for server + nightly backup, firewall), CLI tools.
- Tests: 64 (unit, parsers, real-data reconciliation, HTTP integration, browser e2e incl. passkey).

**Defaults chosen from the data** (see PROJECT_CONTEXT decisions): LOP under Leaves; persistent late = > 60 min on
≥ 10 days; WFH distinct days; extra working day = any punch on an off-day.
