# Career Threads Management System: status update (5 Dec 2026)

**Live version: 133** (published 5 Dec 2026). If v133 has to be rolled back, the previous live version, v131, is still on the app's Versions page.

**Summary:** 10 items fixed or checked · **11 bugs left**, of which **3 are critical**.

---

## ✅ Fixed / done

| # | What | Where | Live in |
|---|---|---|---|
| 1 | **Checkout limits enforced.** *Add Item* counts items already used this semester plus the basket and blocks anything over the limit (Traditional 3, Non-Traditional 3, Accessory 3, Shoes 1). *Checkout* also refuses an over-limit basket. Before this, the screen could show "4 of 3 used". | Checkout | Published |
| 2 | Checkout button only works once a student is selected and the basket has items. | Checkout | v131 |
| 3 | **Connections double-checked; no changes made.** All 5 lists use one SharePoint connection, and every column the app uses exists. | Whole app | No change needed |
| 4 | Student lookup re-tested, by Student ID and by first + last name. | Checkout | Verified |
| 5 | **Seneca branding on all 8 screens:** red header bar, light grey background, white panels, dark section headings. | All screens | v133 |
| 6 | **Same format everywhere:** one header style, titles as "Career Threads – <Screen>", Open Sans in 4 sizes, red main buttons, white-and-red secondary buttons, matching inputs and dropdowns. | All screens | v133 |
| 7 | **Home redesigned:** dark tiles with icons, a whole-tile click with a hover highlight, and a welcome line. | Home | v133 |
| 8 | **Register Student re-laid out** as a 2-column form (Student ID / Seneca Email, First / Last Name, Program). Format hints show inside the boxes. | Register | v133 |
| 9 | Bug fixed: clicking the red edge of the Inventory card on Home opened Student Registration. | Home | v133 |
| 10 | Git repository created: app source, data model, style guide, backlog. | – | – |

---

## 🐞 Bugs still open (11)

### 🔴 Critical: limits or stock can be wrong
| ID | Bug | Effect |
|---|---|---|
| B-1 | The semester is **hardcoded to "2026F"** when Checkout counts a student's usage. | From **1 Jan 2027** every student shows 0 used, so the limits stop working. |
| B-2 | **Name search doesn't load usage.** | A student found by name shows 0 used, so staff can check out past the limit. Duplicate names pick the first match. |
| B-11 | **Inventory can go negative.** Nothing checks stock at checkout. | F_Jackets - S shows −2: 28 received, 30 checked out. |

### 🟠 High
| ID | Bug | Effect |
|---|---|---|
| B-3 | Usage shows blank instead of **0**. | Reads "of 3 used" with no number. |
| B-4 | Return **overwrites the original checkout record**. | Checkout history is lost, and returns aren't limited to the current semester. |
| B-5 | **8 delegation warnings** on Inventory. | Totals silently go wrong once the Transactions list passes 500–2,000 rows. |
| B-6 | Checkout has **no error handling** and no double-click guard. | A failed save still clears the basket and shows "Complete". A double-click can save twice. |

### 🟡 Medium
| ID | Bug | Effect |
|---|---|---|
| B-7 | Intake quantity isn't checked. | Blank, 0, negative or text values aren't blocked. |
| B-8 | Limit messages aren't standard. | Should read "Traditional / Non-Traditional / Accessory / Shoes limit reached". The limits are also typed in separately in several places. |
| B-9 | On Reports, clicking the Discrepancies card does nothing. | No drill-down. |

### ⚪ Low
| ID | Bug | Effect |
|---|---|---|
| B-10 | Eligibility (students and alumni only) is only checked at registration. | Checkout trusts the Students list. |

---

## Other open items (not bugs)
- **Styling follow-ups:**
  - A few modern controls keep default grey and purple details.
  - On Checkout, pressing Tab moves into the section headings.
  - Return and Checkout show student info differently.
- **Accessibility:** about 300 App Checker items, mostly missing screen-reader labels.
- **Cleanup:** remove the unused sample data and dead code, and rename default control names (`Label8`, …).
- **Handover risks:**
  - The lists live on **Ren's personal OneDrive**. Plan a move to a Seneca team site.
  - The app depends on one owner. Add co-owners.

## Proposed next steps
1. Fix **B-1, B-2, B-11**. B-1 must be fixed before 1 Jan 2027.
2. Then B-3, B-8, B-6, B-5.
3. Team decision needed for B-4: should a return give the student their allowance back for the semester?

Details for every item: [BACKLOG.md](BACKLOG.md)
