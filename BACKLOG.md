# Backlog

Priority: 🔴 critical (wrong data or limits can be bypassed) · 🟠 high · 🟡 medium · ⚪ low
"Team" marks items from the team's own to-do list. Everything else comes from the code review of v131.
Every fix must respect the foundation rule: no new lists, no connection changes, and Transactions stays the source of truth.

---

## ✅ Verification

- [x] **V-1 (Team) Verify student lookup still works.** Done 2026-12-05 in Play mode:
  - Lookup by Student ID shows the correct name and program.
  - Lookup by first + last name shows the correct name and program.
  - Re-check after every fix below.

---

## 📝 2026-12-11: Checkout search + return date (published 2026-12-11)

> The live app has moved past the v133 copy in `src/`. Ren and the team added a Recent Transactions screen (`ScrTransactions`), an archive on Home, and a modern `StudentIDInput`. Re-export `src/` before the next restyle.

- **B-13 (✅ fixed, published and tested in Play mode): an old search value stays on Checkout.**
  - Searching by name now clears the Student ID box (`IconSearch.OnSelect` → `Reset(StudentIDInput)`).
  - Searching by ID now clears the First/Last name boxes (`StudentIDInput.OnChange` → `Reset(txtFN); Reset(txtLN)`).
- **B-2: looks fixed by the team.** The name search now loads `colUsage` from `varStudent.StudentID`.
- **B-4 (partly fixed, published; not tested with a real return): return date.** Now Process Return sets `'Transaction Date': Now()`, so the date changes to the return date. The original checkout date is still overwritten. Returns processed before 2026-12-11 keep the old date, so correct those rows in the Transactions list by hand.
- **Return screen tidy-up (✅ published 2026-12-11, checked in Play mode):**
  - The gallery's second line showed the record's internal name (e.g. "Check_Out r122"). `Subtitle8` now shows "Checked out: <date>".
  - **Date Received** (`txtdate`) now shows today's date, the date the item comes back, instead of the checkout date.
- **Still open:** `StudentIDInput.OnChange` still hardcodes `"2026F"` (B-1).

## 📝 2026-12-11: Size dropdown + required email (published 2026-12-11)

See `docs/size-and-email-plan.md` for the formulas.

- **Size dropdown.** Checkout, Intake and Audit now show `Product ▾ | Size ▾ | Quantity`.
  - The size is split from the Product title at the first `" - "`.
  - `Bag` and `Belt` show "One size".
  - No list changes: the same Products record is saved.
- **Required email at Student Registration.**
  - Current students (ID starting with 1) must use an `@myseneca.ca` email.
  - Alumni (ID starting with 0) may use myseneca or a personal email.
  - The email is stored in the existing `Seneca Email` column.
- **Checked in Play after publishing:** Checkout shows Product | Size | Quantity, and F_Shirt fills its first size automatically. On a fresh load the Product box starts blank until staff pick one (the old Product dropdown also started blank).
- **M_Shirt / M_Shirts merged (published 2026-12-11 3:00 PM, checked in Play).** The dropdowns now show one `M_Shirt` with sizes XS, S, M, L and XL. The rule is generic: a plural name joins its singular when both exist. No list data changed. Checked in preview on Checkout, Intake and Audit.
- **Still to test:** one real Checkout, one Intake and one Audit submit with the new dropdowns.

## 🐞 Bugs

### 🔴 B-1 Semester code is hardcoded to `"2026F"` in the Checkout usage lookup
- **Where:** `ScrCheckout` → `'Student ID Input'.OnChange`, where `colUsage` filters on `'Semester Code' = "2026F"`.
- **Impact:** From 2027-01-01, usage counts 0 for everybody, so limits stop working. New checkouts are stamped `2027W`, but usage keeps reading `2026F`.
- **Fix:** Add a named formula to `App.Formulas`:
  ```
  CurrentSemester = Text(Today(),"yyyy") & If(Month(Today())<=4,"W",If(Month(Today())<=8,"S","F"));
  ```
  Then use `CurrentSemester` everywhere: the usage filter, the Checkout Patch, Intake, and Return. Remove the dead expression in `ScrCheckout.OnVisible`.

### 🔴 B-2 Name search doesn't load usage, so limits can be bypassed
- **Where:** `ScrCheckout` → `IconSearch.OnSelect` only sets `varStudent`.
- **Impact:** When a student is found by name, `colUsage` stays empty. The app shows 0 used and lets staff check out beyond the limit.
- **Fix:** After setting `varStudent`, load `colUsage` with the same filter as the ID path. Filter on `varStudent.StudentID` so both paths use one formula. Ideally move it into a single place, such as a hidden button or a named formula/UDF.
- **Also:** When two students share a name, LookUp takes the first one. Warn when `CountRows(Filter(...)) > 1` and ask for the Student ID.

### 🟠 B-3 Usage labels show blank instead of `0`
- **Where:** `lblTradUsed`, `lblNonTradUsed`, `lblAccUsed`, `lblShoesUsed`.
- **Impact:** They read "of 3 used" with no number.
- **Fix:** `Coalesce(Sum(...), 0) & " of 3 used"`. Use `ctRed` / `ctText` instead of `Color.Red` / `Color.Black`.

### 🟠 B-4 Return overwrites the original Checkout transaction
- **Where:** `ScrReturn` → `btnprocessreturn` patches the Checkout row's `'Transaction Type'` to `"Return"`.
- **Impact:** The original checkout is lost from history, which breaks the "Transactions is the source of truth" rule. Return usage is also not filtered by semester.
- **Fix:** Leave the Checkout row as it is and **add** a new `Return` transaction for the same student, product and semester. Change the usage formula to Checkout − Return for the current semester.
- **Needs team decision:** should a return give the student their allowance back? See the questions below.

### 🟠 B-5 (Team) Inventory delegation warnings
- **Where:** `ScrInventory.galInventory`: the Items, Subtitle3, Label8 (Checked Out) and Label10 (On Hand) formulas. There are 8 warnings.
- **Cause:** `Sum(Filter(Transactions, Product.Value = ThisItem.Name && ...))` can't be delegated to SharePoint. Once Transactions passes the row limit (500 by default, 2000 at most), the totals will be **silently wrong**.
- **Fix (no new lists):**
  1. Quick fix: raise the data row limit to 2000 in Settings. This only delays the problem.
  2. Recommended: in `ScrInventory.OnVisible`, load only the needed columns once. Keep the filter delegable, for example on `'Transaction Date'` ≥ a cutoff, or one ClearCollect per transaction type with a delegable `=` on a choice/text column. Then use `GroupBy`/`Sum` on the local collection, so the gallery reads the collection instead of SharePoint.
  3. Longer term: have Intake, Checkout and Audit keep the Inventory list's `Expected Quantity` up to date as they write each Transaction. The gallery then reads one delegable list. Transactions is still the record; Inventory is only a cache.
- Join on the Product **ID** instead of the name text (`Product.Id = ThisItem.ID`), so renaming a product doesn't break the totals.

### 🟠 B-6 Checkout has no error handling and no double-submit guard
- **Where:** `btnCheckout.OnSelect`, which uses ForAll + Patch with one row per unit.
- **Impact:** If one Patch fails, the basket is still cleared and "Checkout Complete" still shows, so the record is only partly saved. A double-click can save the checkout twice.
- **Fix:**
  - Set `varBusy` to true at the start and disable the button while it is true.
  - Wrap the work in `IfError(...)` and clear the basket only on success.
  - Consider one row per product with `Quantity = n` instead of n rows. This needs team agreement because reports may count rows.

### 🟡 B-7 Intake quantity isn't validated
- **Where:** `ScrIntake.btnAddIntake` uses `Value(txtIntakeQuantity.Text)`.
- **Fix:** Block blank, non-numeric, zero, negative and decimal values with a clear message, and set the input's Format to Number. The source dropdown is hardcoded; that is fine for now (see the questions below).

### 🟡 B-8 (Team) Better limit messages
- Use these exact messages: **"Traditional limit reached"**, **"Non-Traditional limit reached"**, **"Accessory limit reached"**, **"Shoes limit reached"**.
- Add Item already names the category, but its wording is `"<cat> limit reached: X of Y …"`. Standardize it to `"<cat> limit reached. X of Y used this semester."`.
- The Checkout block message lists several categories. Use the same wording, one line per category.
- Keep the limits in one named formula, so the numbers in the messages, labels and checks always match:
  ```
  AllocationLimits = Table({Type:"Traditional",Limit:3},{Type:"Non-Traditional",Limit:3},{Type:"Accessory",Limit:3},{Type:"Shoes",Limit:1});
  ```
  The limits are currently hardcoded in the labels (`of 3`, `of 1`), in btnAddItem and in btnCheckout.

### 🟡 B-9 Reports: Discrepancies card does nothing
- `CardDiscrepancies` has no OnSelect, and `varReport` is set but never used. Either wire up the drill-down or remove it.

### 🟠 B-11 Inventory can show negative stock
- **Where:** ScrInventory, Physical Count column.
- **Impact:** F_Jackets - S (5-7) shows −2: 28 received, 30 checked out. Either checkouts were allowed with no stock, or some intake was never recorded.
- **Fix:** Add a stock check to Add Item and Checkout: `available = Intake + AuditAdjustment − Checkout (+ Return)`. Block when the basket would exceed it. Then reconcile the existing data with an Audit adjustment.

### ✅ B-12 Home: the red edge of the Inventory card opens Student Registration (fixed by the new Home tiles, v133)
- **Where:** `ScrHome.Rectangle7_1.OnSelect = Navigate(scrRegisterStudent)`. It should be `Navigate(ScrInventory)`.
- The red edge of the Intake card (`Rectangle7_4`) has no OnSelect at all.

### ⚪ B-10 Eligibility is only checked at registration
- The ID regex runs only when a student is created. Checkout trusts whatever is in the Students list. This is fine as long as the list is curated. Note it for the handover.

---

## 🎨 UI / Standardization (Team)

### ✅ U-1 Seneca branding on every screen: done 2026-12-05 (**published as v133**)
- All hardcoded navy, purple and blue values are replaced with `ct*` tokens.
- Red header bar, light grey background, white panels and cards, dark section bands. See `docs/style-guide.md`.

### ✅ U-2 Consistent layout: done 2026-12-05 (**published as v133**)
- Home: dark Seneca tiles (icon, title, subtitle, red accent, hover highlight) and a welcome line. The whole tile is clickable.
- Register Student: a 2-column form (Student ID | Seneca Email, First | Last Name, Program), with input hints.
- Same header on every screen.
- Same title format: "Career Threads – <Screen>".
- Open Sans everywhere, using only 4 font sizes.
- Primary and secondary button styles; consistent inputs and dropdowns.

### 🟡 U-4 Styling follow-ups
- The modern controls (Return/Checkout name inputs, Audit form, Home cards) still follow the default purple-blue Fluent theme for some details, such as grey input fills and focus colour. Possible fixes:
  - Use a custom Seneca modern theme.
  - Or swap these for classic controls.
- The section bands on Checkout ("Student Information"…) are view-only text inputs, so Tab moves focus into them. Replace them with labels.
- Return: the "Student Information" values sit in grey boxes, while Checkout shows them as plain text. Align the two.

### 🟡 U-3 Accessibility (App Checker)
- After the restyle, App Checker reports 254 accessibility items (the new header and panel shapes added some).
- Add `AccessibleLabel` to all controls, and fix TabIndex and FocusBorder.

---

## 🧹 Cleanup

- **C-1** Remove the unused sample data sources: RadioSample, CustomGallerySample, DropDownSample, ComboBoxSample and ModernCardGallerySample.
- **C-2** Remove the `varReport` variable (see B-9) and the dead code in `ScrCheckout.OnVisible`.
- **C-3** Rename the default control names (`Label8`, `Label10`, `Subtitle3`, `Button5`, …) to meaningful ones for the handover.

## 📦 Handover / risk

- **H-1** The lists are on Ren's **personal OneDrive** site. Plan a move to a Seneca team site before the project ends. This changes connections, so treat it as a separate, planned task.
- **H-2** Make the app co-owned by more than one person. Then publishing doesn't depend on one account.

---

## Suggested order

1. **B-1** and **B-2**: limits break without them, and the B-1 date bug hits on 2027-01-01. Also **B-11**: stock can go negative.
2. **B-3**, **B-8**, **B-6**: small and visible to users.
3. **B-5**, inventory delegation.
4. ~~U-1, U-2~~ (done, live in v133), then **U-4** and **U-3**.
5. **B-4**, after the team decides how returns should work.
6. Cleanup and handover.

## Open questions for the team

1. **Returns:** should a returned item give the student their allowance back for that semester?
2. **Checkout rows:** is one row per unit intentional (for reporting), or can a line be one row with Quantity n?
3. **Donation sources:** keep them hardcoded, or read them from the Transactions `Source` choice column (`Choices(Transactions.Source)`), which needs no new list?
