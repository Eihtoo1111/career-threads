"""Apply the Seneca style system to the exported Power Apps screen YAML.

Usage: python3 tools/restyle.py <in_dir> <out_dir>
Writes <out_dir>/<Screen>.pa.yaml (full screen) and <out_dir>/paste/<Screen>.yaml
(children only, ready to paste into Power Apps Studio).
Only style properties are touched; logic (OnSelect, Items, Text formulas...) is kept as is.
"""
import json, os, re, sys, glob
import yaml

# ---------- per-screen header config ----------
HEADER = {
    'ScrHome':            dict(title='txtCTManage',              home=None,           right=None,        text='Career Threads Management System'),
    'ScrCheckout':        dict(title='lblCareerThreadsCheckout', home='IconHome',     right='IconReset', text='Career Threads – Checkout'),
    'ScrIntake':          dict(title='lblCareerThreadsIntake',   home='Icon6_1',      right=None,        text='Career Threads – Intake'),
    'ScrInventory':       dict(title='Label6',                   home='NavHomeInven', right=None,        text='Career Threads – Inventory'),
    'ScrAudit':           dict(title='Text21',                   home='IconHome_1',   right='Icon5',     text='Career Threads – Inventory Audit'),
    'ScrReturn':          dict(title='txtReturnHEading',         home='IconHome_3',   right='Icon3',     text='Career Threads – Student Return'),
    'scrRegisterStudent': dict(title='lblStuRegister',           home='NavHome',      right=None,        text='Career Threads – Student Registration'),
    'scrReports':         dict(title='TextReports',              home='IconHome_2',   right=None,        text='Career Threads – Reports'),
}
# screens whose content should sit on a white panel
PANEL = {'ScrIntake', 'ScrInventory', 'ScrAudit', 'ScrReturn', 'scrRegisterStudent'}
PRIMARY_BTN = {'btnCheckout', 'btnCompIntake', 'btnCreateStudent'}
SECONDARY_BTN = {'btnAddItem', 'btnAddIntake', 'btnCancel', 'btnregisterstudent'}
SECTION_BANDS = {'Student Information', 'Current Student Usage', "Today's Checkout"}

RED_VALUES = ['RGBA(168, 0, 0, 1)', 'RGBA(184, 0, 0, 1)', 'RGBA(255, 0, 0, 1)', 'Color.Red',
              'RGBA(56, 96, 178, 1)', 'Color.Purple']
FONTS = ["Font.'Open Sans'", "Font.'Lato Black'", 'Font.Arial']


def map_value(prop, v):
    if not isinstance(v, str):
        return v
    navy = 'RGBA(0, 18, 107, 1)'
    if navy in v:
        rep = {'BorderColor': 'ctBorder', 'HoverBorderColor': 'ctRed', 'Color': 'ctText',
               'Fill': 'ctDark', 'PressedFill': 'ctRedDark', 'PressedBorderColor': 'ctRedDark'}.get(prop, 'ctText')
        v = v.replace(navy, rep)
    blk = 'RGBA(0, 0, 0, 1)'
    if blk in v:
        v = v.replace(blk, 'ctBorder' if 'Border' in prop else 'ctText')
    for r in RED_VALUES:
        v = v.replace(r, 'ctRed')
    v = v.replace('RGBA(186, 202, 226, 1)', 'ctRedLight')
    v = v.replace('RGBA(50, 49, 48, 1)', 'ctText')
    v = v.replace('RGBA(166, 166, 166, 1)', 'ctBorderStrong')
    v = v.replace('RGBA(9, 33, 98, 1)', 'ctBorder')
    v = v.replace('RGBA(255, 255, 255, 1)', 'ctWhite')
    v = v.replace('Color.Black', 'ctText')
    v = v.replace('Color.AntiqueWhite', 'ctPanel')
    for f in FONTS:
        v = v.replace(f, 'ctFont')
    return v


def size_token(v):
    m = re.fullmatch(r'=\s*(\d+)\s*', v or '')
    if not m:
        return v
    n = int(m.group(1))
    if n >= 28: return '=ctSizeTitle'
    if n >= 19: return '=ctSizeHeader'
    if n >= 15: return '=ctSizeBody'
    return '=ctSizeSmall'


def style(name, ctl, p, screen):
    t = ctl.split('@')[0]
    for k in list(p):
        p[k] = map_value(k, p[k])
    if t in ('Label', 'ModernText'):
        p['Font'] = '=ctFont'
        if t == 'ModernText' and p.get('BorderColor') == '=ctRed':
            p['BorderColor'] = '=ctBorder'  # red boxes read as validation errors
        if 'Size' in p: p['Size'] = size_token(p['Size'])
        p.setdefault('Color', '=ctText')
    elif t == 'Classic/Button':
        primary = name in PRIMARY_BTN or name not in SECONDARY_BTN
        p.update({
            'Font': '=ctFont', 'Size': '=ctSizeBody', 'FontWeight': '=FontWeight.Semibold',
            'Height': '=ctButtonHeight', 'BorderThickness': '=2',
            'RadiusTopLeft': '=ctRadius', 'RadiusTopRight': '=ctRadius',
            'RadiusBottomLeft': '=ctRadius', 'RadiusBottomRight': '=ctRadius',
            'DisabledFill': '=ctBorder', 'DisabledColor': '=ctTextMuted', 'DisabledBorderColor': '=ctBorder',
        })
        if primary:
            p.update({'Fill': '=ctRed', 'Color': '=ctWhite', 'BorderColor': '=ctRed',
                      'HoverFill': '=ctRedDark', 'HoverColor': '=ctWhite', 'HoverBorderColor': '=ctRedDark',
                      'PressedFill': '=ctRedDark', 'PressedColor': '=ctWhite', 'PressedBorderColor': '=ctRedDark'})
        else:
            p.update({'Fill': '=ctWhite', 'Color': '=ctRed', 'BorderColor': '=ctRed',
                      'HoverFill': '=ctRedLight', 'HoverColor': '=ctRedDark', 'HoverBorderColor': '=ctRedDark',
                      'PressedFill': '=ctRedLight', 'PressedColor': '=ctRedDark', 'PressedBorderColor': '=ctRedDark'})
    elif t == 'ModernButton':
        p['BasePaletteColor'] = '=ctRed'
        p['Height'] = '=ctButtonHeight'
        p['Size'] = '=ctSizeBody'
    elif t == 'Classic/TextInput':
        p['Font'] = '=ctFont'
        if name in SECTION_BANDS:
            p.update({'Fill': '=ctDark', 'Color': '=ctWhite', 'HoverFill': '=ctDark', 'BorderThickness': '=0',
                      'HoverBorderColor': '=ctDark', 'BorderColor': '=ctDark', 'Size': '=ctSizeHeader',
                      'FontWeight': '=FontWeight.Semibold',
                      'RadiusTopLeft': '=ctRadius', 'RadiusTopRight': '=ctRadius',
                      'RadiusBottomLeft': '=0', 'RadiusBottomRight': '=0'})
        else:
            p.update({'Fill': '=ctWhite', 'Color': '=ctText', 'BorderColor': '=ctBorderStrong',
                      'BorderThickness': '=1', 'HoverBorderColor': '=ctRed', 'HoverFill': '=ctWhite',
                      'FocusedBorderColor': '=ctRed', 'FocusedBorderThickness': '=2', 'Size': '=ctSizeBody',
                      'RadiusTopLeft': '=4', 'RadiusTopRight': '=4', 'RadiusBottomLeft': '=4', 'RadiusBottomRight': '=4'})
    elif t in ('Classic/DropDown', 'Classic/ComboBox'):
        p.update({'Font': '=ctFont', 'Fill': '=ctWhite', 'Color': '=ctText', 'BorderColor': '=ctBorderStrong',
                  'ChevronBackground': '=ctRed', 'ChevronFill': '=ctWhite',
                  'ChevronHoverBackground': '=ctRedDark', 'ChevronHoverFill': '=ctWhite',
                  'HoverFill': '=ctRedLight', 'PressedFill': '=ctRed', 'PressedColor': '=ctWhite',
                  'SelectionFill': '=ctRed', 'SelectionColor': '=ctWhite'})
        if t == 'Classic/DropDown':
            p['Size'] = '=ctSizeBody'
    elif t == 'Classic/Icon':
        p['Color'] = '=ctBorder' if name == 'Icon4Divider' else '=ctRed'
    elif t == 'Gallery':
        p['BorderColor'] = '=ctBorder'
        p.setdefault('BorderThickness', '=1')
        p['Fill'] = '=ctWhite'
    elif t == 'Rectangle':
        if p.get('Fill') == '=ctPanel':
            p['Fill'] = '=ctWhite'
    elif t == 'ModernCard':
        p['Fill'] = '=ctWhite'
    # one-off layout fixes so content sits inside the white panel
    if name == 'txtID':
        p.update({'X': '=32', 'Width': '=125'})
    if name == 'galInventory':
        p['Height'] = '=456'
    return p


def header_controls(screen):
    hdr = {f'hdrBar_{screen}': {'Control': 'Rectangle@2.3.0', 'Properties': {
        'BorderThickness': '=0', 'Fill': '=ctRed', 'Height': '=ctHeaderHeight',
        'Width': '=Parent.Width', 'X': '=0', 'Y': '=0'}}}
    out = [hdr]
    if screen in PANEL:
        out.append({f'pnlContent_{screen}': {'Control': 'Rectangle@2.3.0', 'Properties': {
            'BorderColor': '=ctBorder', 'BorderThickness': '=1', 'Fill': '=ctWhite',
            'Height': '=Parent.Height - ctHeaderHeight - 2 * ctGap',
            'Width': '=Parent.Width - 2 * ctMargin',
            'X': '=ctMargin', 'Y': '=ctHeaderHeight + ctGap'}}})
    return out


def apply_header(name, ctl, p, cfg):
    if name == cfg['title']:
        for k in ('BorderColor', 'BorderStyle', 'BorderThickness', 'Fill'):
            p.pop(k, None)
        p.update({'Text': '="%s"' % cfg['text'], 'Color': '=ctWhite', 'Font': '=ctFont',
                  'Size': '=ctSizeTitle', 'FontWeight': '=FontWeight.Semibold',
                  'Align': '=Align.Center', 'VerticalAlign': '=VerticalAlign.Middle',
                  'X': '=80', 'Y': '=0', 'Width': '=Parent.Width - 160', 'Height': '=ctHeaderHeight'})
        if ctl.startswith('ModernText'):
            p.pop('VerticalAlign', None)  # modern text centres vertically by itself
            p['PaddingTop'] = '=14'
            p['Size'] = '=ctSizeTitle * 4 / 3'  # modern text sizes are px, classic are pt
    elif name == cfg['home']:
        p.update({'Color': '=ctWhite', 'X': '=ctMargin', 'Y': '=(ctHeaderHeight - 44) / 2', 'Width': '=44', 'Height': '=44'})
    elif name == cfg['right']:
        p.update({'Color': '=ctWhite', 'X': '=Parent.Width - ctMargin - 44', 'Y': '=(ctHeaderHeight - 44) / 2', 'Width': '=44', 'Height': '=44'})


def process(children, screen, cfg):
    for c in children or []:
        for name, v in c.items():
            p = v.get('Properties') or {}
            style(name, v['Control'], p, screen)
            apply_header(name, v['Control'], p, cfg)
            v['Properties'] = dict(sorted(p.items()))
            process(v.get('Children'), screen, cfg)


# ---------- YAML emitter in Power Apps' style ----------
def scalar(v, ind):
    if '\n' in v:
        keep = v.endswith('\n')
        body = v[:-1] if keep else v
        lead = '2' if body[:1] == ' ' else ''
        pad = ' ' * (ind + 2)
        head = '|' + lead + ('+' if keep else '-')
        return head + '\n' + '\n'.join(pad + l if l else '' for l in body.split('\n'))
    if v == '' or ': ' in v or ' #' in v or v != v.strip() or v[0] in '\'"&*!|>%@`{}[],?-#':
        return json.dumps(v, ensure_ascii=False)
    return v


def emit(obj, ind=0):
    out = []
    pad = ' ' * ind
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = k if re.fullmatch(r"[A-Za-z0-9_.]+", k) else json.dumps(k, ensure_ascii=False)
            if isinstance(v, (dict, list)):
                if not v:
                    out.append(f'{pad}{key}: {{}}' if isinstance(v, dict) else f'{pad}{key}: []')
                else:
                    out.append(f'{pad}{key}:')
                    out.extend(emit(v, ind + 2))
            else:
                out.append(f'{pad}{key}: {scalar(str(v), ind)}')
    elif isinstance(obj, list):
        for item in obj:
            sub = emit(item, ind + 2)
            out.append(pad + '- ' + sub[0].lstrip())
            out.extend(sub[1:])
    return out


def main(src, dst):
    os.makedirs(os.path.join(dst, 'paste'), exist_ok=True)
    for f in sorted(glob.glob(os.path.join(src, '*.pa.yaml'))):
        text = open(f, encoding='utf-8').read()
        d = yaml.load(text, Loader=yaml.BaseLoader)
        if not d or 'Screens' not in d:
            continue
        for sname, s in d['Screens'].items():
            cfg = HEADER[sname]
            sp = s.setdefault('Properties', {})
            sp['Fill'] = '=ctBg'
            sp['LoadingSpinnerColor'] = '=ctRed'
            process(s.get('Children'), sname, cfg)
            s['Children'] = header_controls(sname) + (s.get('Children') or [])
            with open(os.path.join(dst, os.path.basename(f)), 'w', encoding='utf-8') as o:
                o.write('\n'.join(emit(d)) + '\n')
            with open(os.path.join(dst, 'paste', sname + '.yaml'), 'w', encoding='utf-8') as o:
                o.write('\n'.join(emit(s['Children'])) + '\n')
            # round-trip check
            back = yaml.load(open(os.path.join(dst, 'paste', sname + '.yaml')).read(), Loader=yaml.BaseLoader)
            assert back == s['Children'], sname + ' round-trip mismatch'


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
