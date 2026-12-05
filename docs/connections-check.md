# Connections check: 2026-12-05 (v131)

**Result: OK. Nothing was changed.** I checked the exported v131 package only. I made no edits in Studio and published nothing.

## What was checked

1. **Connector.** There is a single SharePoint Online connection (`shared_sharepointonline`), and every list uses it. No other connectors are used.
2. **Lists.** All five lists resolve to the same site, `seneca-my.sharepoint.com/personal/ren_wynter_senecapolytechnic_ca`:
   - Programs - Seneca
   - Students List-Master Record
   - Products
   - Transactions
   - Inventory
3. **Columns.** Every column that the formulas read or write exists in the list's schema. `SemesterCode` and `'Semester Code'` are the same column (display name vs internal name), so the Checkout and Intake writes are consistent.
4. **Live test (Play mode, read-only):**
   - Looking up a student by **ID** returned the correct name and program.
   - Looking up a student by **first + last name** returned the correct name and program.
   - No checkout was submitted.

## Notes and risks (not changed)

- **The lists are on a personal OneDrive site (Ren's).** If that account is deactivated, for example after graduation or a role change, the app loses its data. Before handover, consider moving the lists to a Seneca team or communication site. Moving them means re-pointing the connection, so only do it as a planned task.
- Five unused **sample** data sources ship with the app: RadioSample, CustomGallerySample, DropDownSample, ComboBoxSample and ModernCardGallerySample. They do no harm and can be removed during cleanup (BACKLOG C-1).
- Other people who open the app use their own SharePoint permissions. Every staff user needs at least edit access to Transactions and read access to the other lists.
