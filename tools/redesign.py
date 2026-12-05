"""Layout changes on top of restyle.py (2026-12-05, round 2).

- Home: the six white cards become dark Seneca tiles (icon, title, subtitle, red accent),
  with a welcome line and a tidier grid.
- Register Student: the form is re-laid out in 2 columns
  (Student ID | Seneca Email, First Name | Last Name, Program), with input hints.

Usage: python3 tools/redesign.py <restyled_dir>   (edits files in place, rewrites paste/)
"""
import os, sys
import yaml
sys.path.insert(0, os.path.dirname(__file__))
from restyle import emit  # same YAML writer

TILES = [  # group, name, title, subtitle, icon, target
    ('grpRegister', 'Register', 'Student Registration', 'Register new students and alumni.', 'Icon.AddUser', 'scrRegisterStudent'),
    ('grpCheckout', 'Checkout', 'Checkout', 'Find a student and check out items.', 'Icon.ShoppingCart', 'ScrCheckout'),
    ('grpIntake', 'Intake', 'Intake', 'Record incoming donations.', 'Icon.Download', 'ScrIntake'),
    ('grpInventory', 'Inventory', 'Inventory', 'Check stock for every product.', 'Icon.DetailList', 'ScrInventory'),
    ('grpAudit', 'Audit', 'Audit', 'Count stock and record adjustments.', 'Icon.CheckBadge', 'ScrAudit'),
    ('grpReports', 'Reports', 'Reports', 'Stock alerts and discrepancies.', 'Icon.DocumentWithContent', 'scrReports'),
]
M, GAP, TOP, W, H = 48, 24, 156, 407, 200


def ctl(control, props, group=None):
    d = {'Control': control}
    if group:
        d['Group'] = group
    d['Properties'] = dict(sorted(props.items()))
    return d


def home_children(old):
    keep = {}
    for c in old:
        for n, v in c.items():
            if n in ('hdrBar_ScrHome', 'txtCTManage', 'Button5'):
                keep[n] = v
    out = [{'hdrBar_ScrHome': keep['hdrBar_ScrHome']}, {'txtCTManage': keep['txtCTManage']}]
    out.append({'lblHomeWelcome': ctl('Label@2.5.1', {
        'Text': '="Welcome! Choose a task to get started."', 'Font': '=ctFont', 'Size': '=ctSizeHeader',
        'Color': '=ctText', 'X': f'={M}', 'Y': '=96', 'Width': '=800', 'Height': '=40'})})
    for i, (grp, key, title, sub, icon, target) in enumerate(TILES):
        x = M + (i % 3) * (W + GAP)
        y = TOP + (i // 3) * (H + GAP)
        out += [
            {f'tile{key}': ctl('Rectangle@2.3.0', {'Fill': '=ctDark', 'BorderThickness': '=0',
                                                    'X': f'={x}', 'Y': f'={y}', 'Width': f'={W}', 'Height': f'={H}'}, grp)},
            {f'tileAccent{key}': ctl('Rectangle@2.3.0', {'Fill': '=ctRed', 'BorderThickness': '=0',
                                                          'X': f'={x}', 'Y': f'={y}', 'Width': '=8', 'Height': f'={H}'}, grp)},
            {f'tileIcon{key}': ctl('Classic/Icon@2.5.0', {'Icon': f'={icon}', 'Color': '=ctWhite', 'Fill': '=ctRed',
                                                           'PaddingTop': '=12', 'PaddingBottom': '=12', 'PaddingLeft': '=12', 'PaddingRight': '=12',
                                                           'X': f'={x + 32}', 'Y': f'={y + 32}', 'Width': '=64', 'Height': '=64'}, grp)},
            {f'tileTitle{key}': ctl('Label@2.5.1', {'Text': f'="{title}"', 'Font': '=ctFont', 'Size': '=ctSizeHeader',
                                                     'FontWeight': '=FontWeight.Semibold', 'Color': '=ctWhite',
                                                     'X': f'={x + 32}', 'Y': f'={y + 122}', 'Width': f'={W - 64}', 'Height': '=34'}, grp)},
            {f'tileSub{key}': ctl('Label@2.5.1', {'Text': f'="{sub}"', 'Font': '=ctFont', 'Size': '=ctSizeSmall',
                                                   'Color': '=ctBorder',
                                                   'X': f'={x + 32}', 'Y': f'={y + 158}', 'Width': f'={W - 64}', 'Height': '=26'}, grp)},
            # transparent button on top: makes the whole tile clickable, with a hover/press effect
            {f'btnTile{key}': ctl('Classic/Button@2.2.0', {
                'Text': '=""', 'OnSelect': f'=Navigate({target})', 'Tooltip': f'="Open {title}"',
                'Fill': '=RGBA(0, 0, 0, 0)', 'HoverFill': '=RGBA(255, 255, 255, 0.08)', 'PressedFill': '=RGBA(255, 255, 255, 0.16)',
                'BorderThickness': '=3', 'BorderColor': '=RGBA(0, 0, 0, 0)', 'HoverBorderColor': '=ctRed',
                'PressedBorderColor': '=ctRed', 'FocusedBorderColor': '=ctRed', 'RadiusTopLeft': '=0', 'RadiusTopRight': '=0',
                'RadiusBottomLeft': '=0', 'RadiusBottomRight': '=0',
                'X': f'={x}', 'Y': f'={y}', 'Width': f'={W}', 'Height': f'={H}'}, grp)},
        ]
    b5 = keep['Button5']
    b5['Properties'].update({'X': f'={1366 - M - 240}', 'Y': f'={TOP + 2 * (H + GAP) + 8}', 'Width': '=240'})
    out.append({'Button5': b5})
    return out


REG_CARDS = {  # name: (col, row, hint)
    'StudentID_DataCard1': (0, 0, '9 digits: starts with 1 (student) or 0 (alumni)'),
    'Seneca Email_DataCard1': (1, 0, 'name@myseneca.ca'),
    'First Name_DataCard1': (0, 1, None),
    'Last Name_DataCard1': (1, 1, None),
    'Program_DataCard1': (0, 2, None),
}


def register(children):
    form_w, card_w, card_h = 1240, 620, 112
    for c in children:
        for n, v in c.items():
            p = v['Properties']
            if n == 'Form1':
                p.update({'X': '=63', 'Y': '=ctHeaderHeight + 40', 'Width': f'={form_w}', 'Height': f'={3 * card_h + 8}'})
                for cc in v['Children']:
                    for dn, dv in cc.items():
                        col, row, hint = REG_CARDS[dn]
                        dp = dv['Properties']
                        dp.update({'X': f'={col}', 'Y': f'={row}', 'Width': f'={card_w}', 'Height': f'={card_h}'})
                        if hint:
                            for k in dv['Children']:
                                for kn, kv in k.items():
                                    if kn.startswith('DataCardValue'):
                                        kv['Properties']['HintText'] = f'="{hint}"'
            elif n == 'btnCreateStudent':
                p.update({'X': '=93', 'Y': f'=ctHeaderHeight + 40 + {3 * card_h + 32}', 'Width': '=180'})
            elif n == 'btnCancel':
                p.update({'X': '=289', 'Y': f'=ctHeaderHeight + 40 + {3 * card_h + 32}', 'Width': '=140'})
    return children


def main(d):
    for fname, sname, fn in (('ScrHome.pa.yaml', 'ScrHome', home_children),
                             ('scrRegisterStudent.pa.yaml', 'scrRegisterStudent', register)):
        path = os.path.join(d, fname)
        doc = yaml.load(open(path, encoding='utf-8'), Loader=yaml.BaseLoader)
        s = doc['Screens'][sname]
        s['Children'] = fn(s['Children'])
        open(path, 'w', encoding='utf-8').write('\n'.join(emit(doc)) + '\n')
        open(os.path.join(d, 'paste', sname + '.yaml'), 'w', encoding='utf-8').write('\n'.join(emit(s['Children'])) + '\n')


if __name__ == '__main__':
    main(sys.argv[1])
