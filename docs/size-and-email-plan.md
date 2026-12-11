# Plan: Size dropdown and required email (2026-12-11)

These changes are app-only. No lists, columns or connections change.

## 1. Size dropdown next to Product

Product titles already contain the size, for example `M_Jackets - M (38)` or `F_shirt - M (23-22)`. The app splits each title at the first `" - "`:

- **Product**: the text before `" - "`, e.g. `M_Jackets`.
- **Size**: the text after it, e.g. `M (38)`.
- A product with no `" - "` (no sizes) shows `One size` and the Size dropdown is disabled.

The layout becomes `Product ▾ | Size ▾ | Quantity ▾`. The basket and the transaction still store the **same Products record**, so the Transactions data is unchanged.

```
// Product dropdown: one entry per base product
Items: Sort(Distinct(Products, Trim(First(Split(Title, " - ")).Value)), Value)

// Size dropdown: the sizes of the chosen product
Items: SortByColumns(
    AddColumns(
        Filter(Products, StartsWith(Title, ddProduct.Selected.Value)),
        SizeLabel, If(" - " in Title, Mid(Title, Find(" - ", Title) + 3), "One size")
    ),
    "Title"
)
DisplayMode: If(CountRows(Self.AllItems) <= 1, DisplayMode.Disabled, DisplayMode.Edit)

// The record that is saved: ddSize.Selected
```

`StartsWith` also catches products whose names start with the same text, e.g. `M_Jacket` and `M_Jackets`. Filter on the exact base name instead:

```
Filter(Products, Trim(First(Split(Title, " - ")).Value) = ddProduct.Selected.Value)
```

**Screens with a product picker:**
- Checkout
- Intake
- Audit
- Inventory and Reports, if they filter by product

All of them get the same Product + Size pair. Every dropdown uses the same style (white, `ctBorderStrong`, red chevron) and the same width.

## 2. Email is required at registration

The **Email** box is required, and it is stored in the existing `Seneca Email` column. The rule depends on the Student ID:

| Student ID starts with | Who | Accepted email |
|---|---|---|
| `1` | current student | must end in `@myseneca.ca` |
| `0` | alumni | `@myseneca.ca` **or** any valid personal email |

The box is labelled **"Email (myseneca, or personal for alumni)"**.

```
IsMatch(txtEmail.Text, Match.Email) &&
If(Left(txtStudentID.Text, 1) = "1",
   EndsWith(Lower(txtEmail.Text), "@myseneca.ca"),
   true)
```

**Create Student** is disabled until the email is valid, and an inline message explains why.
