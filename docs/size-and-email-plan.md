# Size dropdown and required email (2026-12-11, as built)

These are app-only changes. No lists, columns or connections were changed. Published 2026-12-11 and checked in Play. The M_Shirt/M_Shirts merge was published at 3:00 PM and checked in Play (M_Shirt shows XS, S, M, L, XL).

## 1. Size dropdown next to Product

Product titles already contain the size, for example `F_Shirt - XXS - S (8 DOWN)` or `M_Pants - M (32/33)`. The app splits each title at the **first** `" - "`, because some sizes also contain `" - "`:

- **Product**: the text before the first `" - "`, e.g. `F_Shirt`.
- **Size**: the rest of the title, e.g. `XXS - S (8 DOWN)`.
- Products with no size (`Bag`, `Belt`) show `One size`.

The layout on each screen is now `Product ▾ | Size ▾ | Quantity`. The saved record is still the **same Products record** as before, so the Transactions data is unchanged.

### Merging singular/plural names (2026-12-11, second change)

The Products list has both `M_Shirt` (size XS) and `M_Shirts` (S, M, L, XL). The dropdowns now show these as one product, `M_Shirt`, with all five sizes.

- **The rule:** when a name ends in "s" and the same name without the "s" also exists, the plural is shown under the singular name. Only `M_Shirt`/`M_Shirts` matched this rule on 2026-12-11.
- **Data:** the Products and Transactions lists are unchanged. Each checkout still saves the exact Products record that was picked.

### Checkout and Intake (classic dropdowns)

Each screen's `OnVisible` starts by building two collections. Building them locally also avoids the delegation warning.

```
ClearCollect(colProductsRaw, AddColumns(Products,
    RawName,   Trim(First(Split(Title, " - ")).Value),
    SizeLabel, If(" - " in Title, Mid(Title, Find(" - ", Title) + 3), "One size")));
ClearCollect(colProducts, AddColumns(colProductsRaw,
    BaseName, If(EndsWith(RawName, "s") && Left(RawName, Len(RawName) - 1) in colProductsRaw.RawName,
                 Left(RawName, Len(RawName) - 1), RawName)));
```

```
// Product (Checkout: ddProductType, Intake: ddIntakeProductType)
Items: Sort(Distinct(colProducts, BaseName), Value)

// Size (Checkout: DropdownProduct, Intake: dpdProducts)
// These keep their old names, so Add Item still reads .Selected.ID / .Name / .AllocationType
Items: Filter(colProducts, BaseName = <Product dropdown>.Selected.Value)
Value: SizeLabel
AllowEmptySelection: false   // the first size is always selected, so Add Item never gets a blank
```

The size is the text after the **first** `" - "`, so sizes that also contain `" - "` stay whole.

New labels:
- `lblSizeTitle` on Checkout.
- `lblIntakeSize` on Intake.

### Audit (modern combo boxes inside FrmAudit)

Audit uses the same merge rule, applied to `Choices([@Transactions].Product)` inside a `With({raw: ...})`.

- **New `cbAuditProductType`** inside `Product Type_DataCard1`:
  - Items: the distinct BaseName values.
  - OnChange: `Reset(DataCardValue9)`
- **`DataCardValue9`** is now the Size box:
  - Items: the choices whose BaseName matches the selected product, plus a `SizeLabel` column.
  - ItemDisplayText: `ThisItem.SizeLabel`
  - X: 216
- **Card Update:** `If(IsBlank(DataCardValue9.Selected.Value), Blank(), {Value: DataCardValue9.Selected.Value})`. This sends only the choice value, not the extra columns.

## 2. Email is required at Student Registration

- The `Seneca Email_DataCard1` card is `Required: true`.
- It is labelled **"Email (myseneca, or personal for alumni)"**.
- The value is still stored in the existing `Seneca Email` column.
- The hint text changes to "name@myseneca.ca or personal email" when the Student ID starts with 0.

| Student ID starts with | Who | Accepted email |
|---|---|---|
| `1` | current student | must end in `@myseneca.ca` |
| `0` | alumni | `@myseneca.ca` **or** any valid personal email |

`btnCreateStudent.OnSelect`:

```
If(
  !IsMatch(DataCardValue4.Text, "[01]\d{8}"), Notify("Student ID must be 9 digits ...", Error),
  !IsMatch(Trim(DataCardValue3.Text), Match.Email), Notify("Email is required: use the student's myseneca email, or a personal email for alumni.", Error),
  Left(DataCardValue4.Text, 1) = "1" && !EndsWith(Lower(Trim(DataCardValue3.Text)), "@myseneca.ca"),
      Notify("Active students must use their @myseneca.ca email. Only alumni (ID starting with 0) may use a personal email.", Error),
  SubmitForm(Form1)
)
```

## Tested in Studio preview (2026-12-11)

- **Registration:**
  - A blank email is rejected.
  - ID `1…` with a gmail address is rejected.
  - ID `0…` with a gmail address passes the email check. In that test the form then stopped on the blank required fields, so no record was written.
- **Checkout:** F_Shirt shows `XXS - S (8 DOWN)`, `M (8 - 10)`, `L (12)` and `XL/XXL (14 UP)`. The first size is preselected.
- **Audit:** F_Shirt shows the same four sizes.

## Not tested yet

- Adding an item and completing a full Checkout or Intake with the new dropdowns. This writes real Transactions.
- Submitting an audit.
