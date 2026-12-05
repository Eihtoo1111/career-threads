# Seneca style guide for the app

Applied 2026-12-05 to every screen. Saved as a draft in Studio; **not yet published**.
All colours, fonts and sizes come from the named formulas in `App.Formulas`. Use the token names below, never hardcoded `RGBA(...)` values or `Color.X`.

## Tokens

| Token | Value | Use |
|---|---|---|
| `ctRed` | `#DA291C` | Header bar, primary buttons, icons, accents |
| `ctRedDark` | `#CD161B` | Hover and pressed state of red controls |
| `ctRedLight` | `#FBE9E8` | Hover fill of secondary buttons and dropdown items |
| `ctDark` | `#262626` | Section bands (e.g. "Student Information") |
| `ctBg` | `#EEF0F2` | Screen background |
| `ctWhite` | white | Panels, cards, inputs |
| `ctPanel` | `#F5F5F5` | Subtle fills |
| `ctBorder` | `#D9DAD6` | Panel, card and gallery borders |
| `ctBorderStrong` | `#8C8F91` | Input and dropdown borders |
| `ctText` / `ctTextMuted` | `#333333` / `#626466` | Body text / secondary text |
| `ctFont` | Open Sans | **Every** text control |
| `ctSizeTitle` / `Header` / `Body` / `Small` | 30 / 20 / 16 / 14 | The only font sizes used |
| `ctHeaderHeight` | 76 | Header bar height |
| `ctMargin` / `ctGap` | 24 / 16 | Outer padding / spacing between items |
| `ctRadius` / `ctButtonHeight` | 6 / 40 | Button corner radius / button height |

## Building blocks

- **Header (every screen):**
  - A red bar `hdrBar_<Screen>` across the full width at the top, `ctHeaderHeight` tall.
  - White title, centred, in the format **"Career Threads – <Screen>"**. Home is just "Career Threads Management System".
  - White Home icon at the left. An optional white reset icon at the right.
- **Background:**
  - Every screen uses `ctBg` (light grey).
  - Form-style screens put their content on a white panel, `pnlContent_<Screen>`, with a `ctBorder` outline.
- **Section bands:** `ctDark` fill with white semibold text at `ctSizeHeader`.
- **Buttons:**
  - Primary (Checkout, Complete Intake, Create Student, Submit, Process Return): red fill, white text.
  - Secondary (Add Item, Cancel, Register Student): white fill, red border, red text.
  - Both use radius `ctRadius`, height `ctButtonHeight`, Open Sans semibold, `ctSizeBody`.
  - A disabled button is grey.
- **Inputs and dropdowns:**
  - White fill, `ctBorderStrong` border that turns red on hover or focus.
  - Dropdowns have a red chevron and red selection.
- **Text:** `ctText` on white. Red is only for accents, column headers and warnings.

Modern ("Fluent") controls measure text size in px, while classic controls use pt. That's why modern titles use `ctSizeTitle * 4 / 3`.

## How it was applied

`tools/restyle.py` rewrites only style properties in the exported screen YAML. Logic formulas are untouched; the script checks this. It writes one paste file per screen.

In Studio, for each screen:
1. Select all controls on the screen and delete them.
2. Select the screen and paste the YAML. Control names are kept, so every formula that refers to them still works.
3. Set the screen's `Fill` to `ctBg`.

After this, App Checker showed **no formula errors**. The only warnings were the same 8 Inventory delegation warnings as before.
