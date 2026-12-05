# Current status: 2026-12-05 (published v131 + saved restyle draft)

| Screen | Status | Notes |
|---|---|---|
| Home | ✅ Working | Cards link to every screen. A separate button opens Return. The Inventory card's red edge opens Register (B-12). |
| Register Student | ✅ Working | Checks the ID format `[01]\d{8}`. Restyled in the draft. |
| Checkout | ✅ Working with known issues | Lookup by ID and by name was verified 2026-12-05. Add Item and Checkout block anything over the limit (fixed earlier). The semester filter is hardcoded to `2026F` (B-1). Name search doesn't load usage (B-2). |
| Intake | ✅ Working | Quantity isn't validated (B-7). The source dropdown is hardcoded. |
| Inventory | ⚠️ Working, with delegation warnings | Counts come straight from Transactions on the client side. 8 delegation warnings (B-5). |
| Audit | ✅ Working | Adjustments are written to Transactions with SubmitForm. |
| Reports | ⚠️ Partial | Reads the Inventory list (low stock, out of stock, discrepancies). The Discrepancies card has no OnSelect. |
| Return | ⚠️ Works but changes history | Overwrites the original Checkout row instead of adding a Return row (B-4). |

## Done recently

- **Seneca restyle of every screen** (U-1, U-2). Saved in Studio, **not published yet**. See `style-guide.md`. Student lookup re-tested in preview after the restyle: OK.

- Checkout limit enforcement: Add Item checks usage plus basket against the limit, and Checkout blocks anything over the limit (v12x).
- Seneca theme tokens added to App.Formulas.
- Connections fixed by the team; double-checked 2026-12-05 (see `connections-check.md`).
- Student lookup verified 2026-12-05, by ID and by name.

## App Checker summary (v131)

- **Errors:** 0
- **Delegation:** 8 warnings, all on `ScrInventory.galInventory`
- **Formula:** ForAll with mutation on `btnCheckout` and `btnCompIntake`; unused variable `varReport`
- **Accessibility:**
  - 95 controls without an accessible label
  - 45 TabIndex issues
  - 16 focus border issues
