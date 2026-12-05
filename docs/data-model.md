# Data model and business rules

All five lists are on the SharePoint site
`https://seneca-my.sharepoint.com/personal/ren_wynter_senecapolytechnic_ca`
and the app reaches all of them through **one** SharePoint connector connection.

## Lists

| List (app name) | Purpose | Columns used by the app |
|---|---|---|
| **Programs - Seneca** | Program lookup | Title, `field_1` = *Program Name*, DisplayName |
| **Students List-Master Record** | Eligible students and alumni | Title, StudentID, FirstName, LastName, SenecaEmail, Program (lookup → Programs) |
| **Products** | Catalogue of item types | Title, `field_1` = *AllocationType* (Traditional / Non-Traditional / Accessory / Shoes) |
| **Transactions** | **Source of truth.** One row for every movement of stock | Title, TransactionType (choice), Student (lookup), Product (lookup), Quantity, TransactionDate, SemesterCode = *Semester Code*, Source (choice), AdjustmentReason (choice), AllocationType = *Allocation Type* |
| **Inventory** | Audit snapshot per product | Title, Product (lookup), CurrentQuantity = *Expected Quantity*, PhysicalQuantity = *Physical Quantity*, LastAuditDate |

### Transaction types in use
`Checkout`, `Intake`, `AuditAdjustment`, `Return`. Return is currently written by changing the type on an existing Checkout row. See BACKLOG B-4.

## Business rules

- **Eligibility:** only current students and alumni.
  - Register Student checks that the Student ID matches `[01]\d{8}`: 9 digits, starting with `1` for active students or `0` for alumni.
- **Per-semester limits per student:**

  | Allocation type | Limit |
  |---|---|
  | Traditional | 3 |
  | Non-Traditional | 3 |
  | Accessory | 3 |
  | Shoes | 1 |

- **Semester code:** `yyyy` + `W` (Jan–Apr), `S` (May–Aug) or `F` (Sep–Dec). Example: `2026F`.
- **Usage** is the sum of `Quantity` over the student's Checkout transactions in the current semester.
- **Stock on hand** = Intake + AuditAdjustment − Checkout, computed from Transactions on the Inventory screen.

## Theme tokens (App.Formulas)

| Token | Value |
|---|---|
| `ctRed` | `#DA291C` (Seneca red) |
| `ctRedDark` | `#CD161B` |
| `ctWhite` | White |
| `ctPanel` | `#F5F5F5` |
| `ctBorder` | `#D9DAD6` |
| `ctText` | `#333333` |
| `ctTextMuted` | `#626466` |
| `ctSuccess` | `#2E7D32` |
| `ctFont` | Open Sans |
| Sizes | Title 30, Header 20, Body 16, Small 14 |
| Spacing | Margin 24, Gap 16, Radius 6, Button height 40 |

Every screen should use these tokens instead of hardcoded colours and sizes. See BACKLOG U-1.
