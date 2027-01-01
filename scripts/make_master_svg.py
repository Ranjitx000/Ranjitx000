"""
Generates an editorial frosted-glass studio profile SVG (assets/master-profile.svg)
inspired by the Frosted Folder Lookbook (#090a08 matte table, #62c8d4 sea-glass
teal acrylic, #f3f7f9 gallery paper prints, chrome clips) and Scanner Card Stream
(subtle #a78bfa translucent scanner beam and quiet lavender accents).

Compatible with GitHub's SVG sanitizer (no <script> or <foreignObject>), legible
on frame 0, and automatically synced with data/contributions.json.
"""
import base64
import datetime as dt
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO_ROOT, "assets", "master-profile.svg")

# --- Editorial Frosted Studio Palette (matching FrostedFolderLookbook + ScannerCardStream) ---
STAGE = "#090a08"
TINT = "#62c8d4"
TINT_SOFT = "#8ed8e1"
TINT_DIM = "#2b565e"
SCAN_VIOLET = "#a78bfa"
PAPER = "#f3f7f9"
PAPER_SHADE = "#d8e3e8"
INK = "#10242b"
INK_MUTED = "#5d7077"

GLASS_TOP = "#0c222a"
GLASS_BOT = "#071419"
GLASS_BORDER = "#244952"
HAIRLINE = "#1c3339"

TEXT = "#f1fbfc"
TEXT_SOFT = "#c5dfe3"
TEXT_MUTED = "#729096"

HEAT_PALETTE = ["#131c1f", "#1a3c44", "#2e6974", "#62c8d4", "#dff3f6"]

W = 1040
H = 1600

FONT_SANS = "'Inter','Helvetica Neue','Segoe UI',-apple-system,'Liberation Sans',sans-serif"
FONT_MONO = "'JetBrains Mono','SF Mono','Fira Code',Consolas,'DejaVu Sans Mono',ui-monospace,monospace"


def esc(s):
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def load_contributions():
    path = os.path.join(REPO_ROOT, "data", "contributions.json")
    if not os.path.exists(path):
        days = [0] * (52 * 7)
        return {
            "days": days,
            "total": 0,
            "current_streak": 0,
            "longest_streak": 0,
            "best_day": 0,
            "active_days": 0,
            "total_days": len(days),
            "avg_active": 0.0,
            "active_pct": 0,
        }
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    days = raw.get("days", [])
    total = raw.get("total", sum(days))
    best = raw.get("best_day", max(days) if days else 0)
    current = raw.get("current_streak", 0)
    longest = raw.get("longest_streak", 0)
    active_days = sum(1 for c in days if c > 0)
    total_days = max(len(days), 1)
    avg_active = round(total / active_days, 1) if active_days else 0.0
    active_pct = round(100 * active_days / total_days)
    return {
        "days": days,
        "total": total,
        "current_streak": current,
        "longest_streak": longest,
        "best_day": best,
        "active_days": active_days,
        "total_days": len(days),
        "avg_active": avg_active,
        "active_pct": active_pct,
    }


def load_portrait_b64():
    path = os.path.join(REPO_ROOT, "assets", "choso-output.png")
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


# --- Quiet monoline vector icons ---
def icon_github(x, y, color=TEXT, size=13):
    s = size / 16.0
    return (
        f'<g transform="translate({x},{y}) scale({s:.3f})" fill="{color}">'
        f'<path d="M8 .5C3.58.5 0 4.08 0 8.5c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
        f'0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52'
        f'-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2'
        f'-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82'
        f'.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 '
        f'2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 '
        f'1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8.5C16 4.08 12.42.5 8 .5Z"/></g>'
    )


def icon_linkedin(x, y, color=TINT_SOFT, size=13):
    s = size / 16.0
    return (
        f'<g transform="translate({x},{y}) scale({s:.3f})" fill="{color}">'
        f'<rect x="1.5" y="1.5" width="13" height="13" rx="2.5" fill="none" stroke="{color}" stroke-width="1.35"/>'
        f'<circle cx="5.2" cy="5.2" r="1.0"/>'
        f'<rect x="4.3" y="7" width="1.8" height="5.2" rx="0.4"/>'
        f'<path d="M8.1 7h1.7v.8c.3-.5.9-.95 1.85-.95 1.4 0 2.2.9 2.2 2.55v2.8H12V9.8c0-.78-.32-1.3-1.05-1.3'
        f'-.68 0-1.1.48-1.1 1.25v2.45H8.1V7Z"/></g>'
    )


def icon_mail(x, y, color=TEXT_SOFT, size=13):
    s = size / 16.0
    return (
        f'<g transform="translate({x},{y}) scale({s:.3f})" fill="none" stroke="{color}" '
        f'stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">'
        f'<rect x="1.5" y="3" width="13" height="10" rx="2"/>'
        f'<path d="M2 4.2l6 4.5 6-4.5"/></g>'
    )


def frosted_panel(x, y, w, h, title, right_label="", content="", rx=12, header_h=34):
    right_svg = ""
    if right_label:
        right_svg = (
            f'<text x="{x + w - 18}" y="{y + 21.5}" fill="{TEXT_MUTED}" '
            f'font-family="{FONT_MONO}" font-size="9.2" letter-spacing="1.8" text-anchor="end">{esc(right_label.upper())}</text>'
        )
    return f'''
  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#acrylicPanel)" stroke="{GLASS_BORDER}" stroke-width="1"/>
    <rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{header_h}" rx="{rx}" fill="#102932" opacity="0.42"/>
    <rect x="{x + 1}" y="{y + header_h - 8}" width="{w - 2}" height="9" fill="#102932" opacity="0.42"/>
    <line x1="{x + 14}" y1="{y + 0.6}" x2="{x + w - 14}" y2="{y + 0.6}" stroke="url(#chromeEdge)" stroke-width="1" opacity="0.65"/>
    <line x1="{x}" y1="{y + header_h}" x2="{x + w}" y2="{y + header_h}" stroke="{HAIRLINE}" stroke-width="1"/>
    <circle cx="{x + 17}" cy="{y + header_h/2:.1f}" r="2.6" fill="{TINT}"/>
    <text x="{x + 28}" y="{y + 21.5}" fill="{TEXT_SOFT}" font-family="{FONT_MONO}" font-size="9.8" font-weight="500" letter-spacing="2.2">{esc(title.upper())}</text>
    {right_svg}
    {content}
  </g>'''


def frost_pill(x, y, label, font_size=9.8, pad_x=11, h=24, width=None):
    if width is None:
        width = max(48, int(round(len(label) * (font_size * 0.65) + pad_x * 2)))
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{h}" rx="5" '
        f'fill="#112b33" fill-opacity="0.72" stroke="{TINT}" stroke-opacity="0.28" stroke-width="0.9"/>'
        f'<text x="{x + width/2:.1f}" y="{y + h/2 + 3.4:.1f}" fill="{TEXT}" '
        f'font-family="{FONT_MONO}" font-size="{font_size}" letter-spacing="0.4" text-anchor="middle">{esc(label)}</text>',
        width,
    )


def ring_gauge(cx, cy, r, pct, stroke_color, track_color="#162930", stroke_w=4.2, label_top="", label_sub=""):
    circ = 2 * math.pi * r
    dash = circ * max(0, min(100, pct)) / 100.0
    sub = (
        f'<text x="{cx}" y="{cy + 12}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="7.8" letter-spacing="1.4" text-anchor="middle">{esc(label_sub)}</text>'
        if label_sub
        else ""
    )
    return f'''
    <g>
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{track_color}" stroke-width="{stroke_w}"/>
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{stroke_color}" stroke-width="{stroke_w}"
              stroke-linecap="round" stroke-dasharray="{dash:.1f} {circ:.1f}"
              transform="rotate(-90 {cx} {cy})"/>
      <text x="{cx}" y="{cy + (0 if label_sub else 5)}" fill="{TEXT}" font-family="{FONT_SANS}"
            font-size="16" font-weight="500" text-anchor="middle">{esc(label_top)}</text>
      {sub}
    </g>'''


def build_svg():
    contrib = load_contributions()
    days = contrib["days"]
    total = contrib["total"]
    current_streak = contrib["current_streak"]
    longest_streak = contrib["longest_streak"]
    best_day = contrib["best_day"]
    active_days = contrib["active_days"]
    total_days = contrib["total_days"]
    avg_active = contrib["avg_active"]
    active_pct = contrib["active_pct"]

    portrait_b64 = load_portrait_b64()

    defs = f'''
  <defs>
    <radialGradient id="studioTableGlow" cx="50%" cy="22%" r="68%">
      <stop offset="0%" stop-color="{TINT}" stop-opacity="0.14"/>
      <stop offset="48%" stop-color="{TINT}" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="{STAGE}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="tableBottomGlow" cx="50%" cy="92%" r="48%">
      <stop offset="0%" stop-color="{TINT}" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="{STAGE}" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="acrylicPanel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{GLASS_TOP}" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="{GLASS_BOT}" stop-opacity="0.94"/>
    </linearGradient>

    <linearGradient id="frostedFolder" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#194f5c" stop-opacity="0.85"/>
      <stop offset="20%" stop-color="#092d38" stop-opacity="0.95"/>
      <stop offset="58%" stop-color="#051c27" stop-opacity="0.97"/>
      <stop offset="84%" stop-color="#072834" stop-opacity="0.94"/>
      <stop offset="100%" stop-color="#1b5360" stop-opacity="0.86"/>
    </linearGradient>

    <linearGradient id="chromeSpine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f6fcfc" stop-opacity="0.92"/>
      <stop offset="30%" stop-color="#c4e8ec" stop-opacity="0.62"/>
      <stop offset="35%" stop-color="#eef9fa" stop-opacity="0.74"/>
      <stop offset="65%" stop-color="#a0d8df" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#78c4ce" stop-opacity="0.34"/>
    </linearGradient>

    <linearGradient id="chromeEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#dff3f6" stop-opacity="0"/>
      <stop offset="30%" stop-color="#dff3f6" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.78"/>
      <stop offset="70%" stop-color="#9adce4" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#dff3f6" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="chromeClip" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8fa1a6"/>
      <stop offset="32%" stop-color="#f6fbfc"/>
      <stop offset="52%" stop-color="#7c8d92"/>
      <stop offset="76%" stop-color="#eef6f7"/>
      <stop offset="100%" stop-color="#6d7d82"/>
    </linearGradient>

    <linearGradient id="binderMetal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2c3134"/>
      <stop offset="38%" stop-color="#0c0e0f"/>
      <stop offset="100%" stop-color="#1b1f21"/>
    </linearGradient>

    <linearGradient id="coverSheen" x1="0" y1="0" x2="1" y2="0.8">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="46%" stop-color="#e2fcff" stop-opacity="0.09"/>
      <stop offset="54%" stop-color="#e2fcff" stop-opacity="0.03"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="paperCard" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f8fbfc"/>
      <stop offset="100%" stop-color="#e6eef2"/>
    </linearGradient>

    <linearGradient id="scanBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{SCAN_VIOLET}" stop-opacity="0"/>
      <stop offset="45%" stop-color="{SCAN_VIOLET}" stop-opacity="0.18"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.48"/>
      <stop offset="55%" stop-color="{SCAN_VIOLET}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{SCAN_VIOLET}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="sparkLine" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{TINT}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{TINT}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="wmChrome" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="42%" stop-color="#a9c3ca"/>
      <stop offset="56%" stop-color="#f4fdff"/>
      <stop offset="100%" stop-color="#7fa3ad"/>
    </linearGradient>

    <filter id="printShadow" x="-15%" y="-15%" width="130%" height="140%">
      <feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000000" flood-opacity="0.62"/>
    </filter>
    <filter id="softPeak" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="filmGrain">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/>
      <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.045 0"/>
    </filter>

    <clipPath id="outerClip"><rect x="0" y="0" width="{W}" height="{H}" rx="16"/></clipPath>
    <clipPath id="portraitClip"><rect x="54" y="88" width="212" height="222" rx="8"/></clipPath>
    <clipPath id="heatClip"><rect x="84" y="726" width="742" height="106" rx="4"/></clipPath>
    <clipPath id="photoClip1"><rect x="64" y="1178" width="194" height="102" rx="2"/></clipPath>
  </defs>'''

    parts = []

    # 0. Matte dark studio table + calm radial teal glow + faint film grain
    parts.append(f'''
  <g clip-path="url(#outerClip)">
    <rect width="{W}" height="{H}" fill="{STAGE}"/>
    <rect width="{W}" height="{H}" fill="url(#studioTableGlow)"/>
    <rect width="{W}" height="{H}" fill="url(#tableBottomGlow)"/>
    <rect width="{W}" height="{H}" filter="url(#filmGrain)" opacity="0.55"/>
  </g>
  <rect x="0.6" y="0.6" width="{W-1.2}" height="{H-1.2}" rx="16" fill="none" stroke="{GLASS_BORDER}" stroke-width="1"/>''')

    # 1. Quiet Editorial Header Bar
    parts.append(f'''
  <g>
    <line x1="0" y1="48" x2="{W}" y2="48" stroke="{HAIRLINE}" stroke-width="1"/>
    <circle cx="38" cy="24" r="3" fill="{TINT}"/>
    <text x="50" y="27.5" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10" letter-spacing="2.6">FILE 01  ·  RANJIT RAMESH PAWAR</text>
    <text x="{W - 38}" y="27.5" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2.4" text-anchor="end">STUDIO ARCHIVE  ·  2027</text>
  </g>''')

    # 2. Hero Stage — Frosted Plastic Folder Flat-Lay
    if portrait_b64:
        p_img = (
            f'<image href="data:image/png;base64,{portrait_b64}" x="54" y="88" width="212" height="222" '
            f'preserveAspectRatio="xMidYMid slice" style="mix-blend-mode:lighten" opacity="0.92" clip-path="url(#portraitClip)"/>'
        )
    else:
        p_img = (
            f'<rect x="54" y="88" width="212" height="222" rx="8" fill="#0b2a33"/>'
            f'<text x="160" y="204" fill="{TEXT_SOFT}" font-family="{FONT_MONO}" font-size="11" letter-spacing="2" text-anchor="middle">PORTRAIT</text>'
        )

    parts.append(f'''
  <g filter="url(#printShadow)">
    <rect x="274" y="206" width="10" height="62" rx="4" fill="#2c6672" opacity="0.88"/>
    <rect x="36" y="74" width="240" height="266" rx="11" fill="url(#frostedFolder)" stroke="{TINT}" stroke-opacity="0.52" stroke-width="1"/>
    <rect x="54" y="88" width="212" height="222" rx="8" fill="#06141a"/>
    {p_img}
    <rect x="36" y="74" width="240" height="266" rx="11" fill="url(#coverSheen)"/>
    <rect x="36" y="74" width="14" height="266" rx="3" fill="url(#chromeSpine)"/>
    <g transform="translate(50,62) scale(0.54)" fill="none" stroke="url(#chromeClip)" stroke-width="3.6" stroke-linecap="round">
      <path d="M9 26V72a4.5 4.5 0 0 0 9 0V12a8 8 0 0 0-16 0V80a10 10 0 0 0 20 0V30"/>
    </g>
    <g transform="translate(232,188) scale(0.48)">
      <path d="M80 15C60 19 46 27 31 23.5a9 9 0 1 0 0 17C46 37 60 45 80 49" fill="none" stroke="url(#chromeClip)" stroke-width="3" stroke-linecap="round"/>
      <path d="M76 5h30a5 5 0 0 1 5 5v44a5 5 0 0 1-5 5H76z" fill="url(#binderMetal)"/>
      <rect x="88" y="5" width="7" height="54" fill="#ffffff" opacity="0.16"/>
      <line x1="76" y1="5" x2="76" y2="59" stroke="#475569" stroke-width="1.4"/>
    </g>
    <text x="58" y="326" fill="{TEXT_SOFT}" font-family="{FONT_MONO}" font-size="8.2" letter-spacing="2.2" opacity="0.82">HANDLE WITH CARE</text>
    <text x="262" y="326" fill="{TINT_SOFT}" font-family="{FONT_MONO}" font-size="8.2" letter-spacing="1.6" text-anchor="end">01 / 04</text>
  </g>''')

    # 2B. Center Quiet Editorial Identity
    parts.append(f'''
  <g>
    <text x="312" y="96" fill="{TINT}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2.8">●  FULL STACK DEVELOPER</text>
    <text x="312" y="128" fill="{TEXT_MUTED}" font-family="{FONT_SANS}" font-size="14" font-weight="300">Hello, I&apos;m</text>
    <text x="312" y="168" fill="{TEXT}" font-family="{FONT_SANS}" font-size="31" font-weight="400" letter-spacing="3.2">RANJIT RAMESH PAWAR</text>
    <text x="312" y="198" fill="{TINT_SOFT}" font-family="{FONT_MONO}" font-size="10.8" letter-spacing="1.9">WEB APPLICATIONS  ·  APIS  ·  AI EXPERIENCES</text>

    <line x1="312" y1="218" x2="360" y2="218" stroke="{TINT}" stroke-width="1" opacity="0.65"/>
    <text x="312" y="242" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="12.5" font-weight="300">Turning ideas into real-world software with clean architecture,</text>
    <text x="312" y="260" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="12.5" font-weight="300">calm interfaces, and steady daily craft.</text>

    <text x="312" y="286" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="2">INDIA  ·  SYSTEM DESIGN  ·  CODE &amp; COFFEE</text>

    <rect x="312" y="304" width="118" height="36" rx="18" fill="#0d2229" stroke="{TINT}" stroke-opacity="0.4" stroke-width="1"/>
    {icon_github(330, 315.5, TEXT, 13)}
    <text x="351" y="326.5" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2">GITHUB</text>
    <text x="415" y="326.5" fill="{TINT}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">↗</text>

    <rect x="442" y="304" width="126" height="36" rx="18" fill="#0d2229" stroke="{GLASS_BORDER}" stroke-width="1"/>
    {icon_linkedin(459, 315.5, TINT_SOFT, 13)}
    <text x="480" y="326.5" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2">LINKEDIN</text>
    <text x="553" y="326.5" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">↗</text>

    <rect x="580" y="304" width="110" height="36" rx="18" fill="#0d2229" stroke="{GLASS_BORDER}" stroke-width="1"/>
    {icon_mail(597, 315.5, TEXT_SOFT, 13)}
    <text x="617" y="326.5" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2">EMAIL</text>
    <text x="676" y="326.5" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">↗</text>
  </g>''')

    # 2C. Right Minimal Lookbook Index Card
    parts.append(f'''
  <g filter="url(#printShadow)">
    <rect x="776" y="74" width="228" height="266" rx="12" fill="url(#acrylicPanel)" stroke="{GLASS_BORDER}" stroke-width="1"/>
    <rect x="794" y="92" width="192" height="148" rx="6" fill="url(#paperCard)" opacity="0.96"/>
    <line x1="812" y1="118" x2="968" y2="118" stroke="#cbd8de" stroke-width="1"/>
    <line x1="812" y1="136" x2="968" y2="136" stroke="#cbd8de" stroke-width="1"/>
    <line x1="812" y1="154" x2="968" y2="154" stroke="#cbd8de" stroke-width="1"/>
    <line x1="812" y1="172" x2="968" y2="172" stroke="#cbd8de" stroke-width="1"/>
    <line x1="812" y1="190" x2="968" y2="190" stroke="#cbd8de" stroke-width="1"/>
    <line x1="812" y1="208" x2="968" y2="208" stroke="#cbd8de" stroke-width="1"/>
    <text x="812" y="112" fill="{INK_MUTED}" font-family="{FONT_MONO}" font-size="8.2" letter-spacing="2">INDEX SHEET</text>
    <text x="812" y="150" fill="{INK}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600">Better Code.</text>
    <text x="812" y="168" fill="{INK}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600">Brighter Tomorrow.</text>
    <circle cx="960" cy="219" r="3" fill="{TINT}"/>
    <text x="796" y="286" fill="none" stroke="url(#wmChrome)" stroke-width="1.5" font-family="{FONT_SANS}" font-size="34" font-weight="800" font-style="italic" letter-spacing="2.2">Ranjit</text>
    <line x1="796" y1="304" x2="984" y2="304" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="796" y="322" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="1.8">19.75°N · 75.71°E</text>
    <text x="984" y="322" fill="{TINT}" font-family="{FONT_MONO}" font-size="8.5" text-anchor="end">LIVE</text>
  </g>''')

    # 3. Three-Column Frosted Command Deck
    deck_y, deck_h = 368, 278

    neo_rows = [
        ("OS", "Windows 11 / Linux"),
        ("Host", "Developer Workstation"),
        ("Editor", "VS Code"),
        ("Frontend", "React · JS · HTML · CSS"),
        ("Backend", "Node.js · Express · Python"),
        ("Database", "MongoDB · MySQL"),
        ("Tools", "Git · Docker · REST"),
        ("Status", "Always Learning"),
    ]
    neo_svg = (
        f'<text x="54" y="429" fill="{TEXT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">ranjit@developer</text>'
        f'<text x="328" y="429" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.5" text-anchor="end">UPTIME ∞</text>'
        f'<line x1="54" y1="440" x2="328" y2="440" stroke="{HAIRLINE}" stroke-width="1"/>'
    )
    for idx, (k, v) in enumerate(neo_rows):
        ry = 463 + idx * 22
        vc = TINT_SOFT if k == "Status" else TEXT_SOFT
        neo_svg += (
            f'<text x="54" y="{ry}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.6" letter-spacing="1.1">{esc(k.upper())}</text>'
            f'<text x="136" y="{ry}" fill="{vc}" font-family="{FONT_MONO}" font-size="10.8">{esc(v)}</text>'
        )
    parts.append(frosted_panel(36, deck_y, 310, deck_h, "profile specs", "01", neo_svg))

    about_svg = f'''
    <text x="383" y="432" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="12.2" font-weight="300">I&apos;m a Full Stack Developer focused on</text>
    <text x="383" y="451" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="12.2" font-weight="300">building thoughtful, scalable web</text>
    <text x="383" y="470" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="12.2" font-weight="300">applications that solve real problems</text>
    <text x="383" y="489" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="12.2" font-weight="300">and feel calm and effortless to use.</text>

    <line x1="383" y1="510" x2="657" y2="510" stroke="{HAIRLINE}" stroke-width="1"/>

    <text x="383" y="538" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.6">LEARNING</text>
    <text x="657" y="538" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10.5" text-anchor="end">System Design</text>
    <line x1="383" y1="551" x2="657" y2="551" stroke="{HAIRLINE}" stroke-width="0.8"/>

    <text x="383" y="576" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.6">BUILDING</text>
    <text x="657" y="576" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10.5" text-anchor="end">AI Web Platforms</text>
    <line x1="383" y1="589" x2="657" y2="589" stroke="{HAIRLINE}" stroke-width="0.8"/>

    <text x="383" y="614" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9" letter-spacing="1.6">STATUS</text>
    <text x="657" y="614" fill="{TINT_SOFT}" font-family="{FONT_MONO}" font-size="10.5" text-anchor="end">● Open to Collaborate</text>'''
    parts.append(frosted_panel(365, deck_y, 310, deck_h, "statement", "02", about_svg))

    kpis = [
        (712, 418, f"{total:,}", "CONTRIBUTIONS"),
        (854, 418, f"{current_streak}d", "CURRENT STREAK"),
        (712, 490, f"{longest_streak}d", "LONGEST STREAK"),
        (854, 490, f"{best_day}", "PEAK DAY"),
    ]
    metrics_svg = ""
    for kx, ky, val, lbl in kpis:
        metrics_svg += (
            f'<rect x="{kx}" y="{ky}" width="132" height="62" rx="8" fill="#0c2026" stroke="{HAIRLINE}" stroke-width="1"/>'
            f'<text x="{kx + 14}" y="{ky + 22}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.2" letter-spacing="1.3">{esc(lbl)}</text>'
            f'<text x="{kx + 14}" y="{ky + 49}" fill="{TEXT}" font-family="{FONT_SANS}" font-size="22" font-weight="500">{esc(val)}</text>'
        )

    weekly_totals = [sum(days[wi * 7 : (wi + 1) * 7]) for wi in range(max(1, len(days) // 7))]
    spark_weeks = weekly_totals[-16:] if len(weekly_totals) >= 16 else (weekly_totals or [0])
    smax = max(spark_weeks) if max(spark_weeks) > 0 else 1
    sx0, sx1, sy_top, sy_bot = 724, 974, 592, 622
    pts = [
        (sx0 + (sx1 - sx0) * (i / max(len(spark_weeks) - 1, 1)), sy_bot - (sy_bot - sy_top) * (wv / smax))
        for i, wv in enumerate(spark_weeks)
    ]
    line_d = " ".join(f"{'M' if i==0 else 'L'}{px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
    area_d = f"{line_d} L{sx1:.1f},{sy_bot} L{sx0:.1f},{sy_bot} Z"
    last_px, last_py = pts[-1]

    metrics_svg += f'''
    <rect x="712" y="564" width="274" height="66" rx="8" fill="#08171c" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="724" y="580" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.4" letter-spacing="1.4">16-WK VELOCITY</text>
    <text x="974" y="580" fill="{TINT_SOFT}" font-family="{FONT_MONO}" font-size="8.6" text-anchor="end">avg {avg_active}/day</text>
    <path d="{area_d}" fill="url(#sparkLine)"/>
    <path d="{line_d}" fill="none" stroke="{TINT}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>
    <circle cx="{last_px:.1f}" cy="{last_py:.1f}" r="2.8" fill="{TEXT}"/>'''
    parts.append(frosted_panel(694, deck_y, 310, deck_h, "live telemetry", "03", metrics_svg))

    # 4. Full-Width Contribution Archive
    obs_y, obs_h = 668, 230
    nonzero = sorted(c for c in days if c > 0)
    thresholds = (
        [0, nonzero[int(len(nonzero) * 0.40)], nonzero[int(len(nonzero) * 0.70)], max(nonzero[int(len(nonzero) * 0.92)], 1)]
        if nonzero
        else [0, 1, 2, 3]
    )

    def level_for(cnt):
        if cnt <= 0:
            return 0
        for ti, th in enumerate(thresholds):
            if cnt <= th:
                return ti
        return len(thresholds)

    BOX, GAP, DAYS_COL = 11.5, 2.5, 7
    CELL = BOX + GAP
    GX, GY = 84, 730
    display_weeks = min(53, max(1, (len(days) + 6) // 7))

    today = dt.date.today()
    month_names = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    month_labels, seen_m = [], set()
    for wi in range(display_weeks):
        ad = today - dt.timedelta(weeks=(display_weeks - 1 - wi))
        key = (ad.year, ad.month)
        if key not in seen_m and (wi == 0 or wi >= 2):
            seen_m.add(key)
            mx = GX + wi * CELL
            if mx < GX + display_weeks * CELL - 24:
                month_labels.append(
                    f'<text x="{mx:.1f}" y="{GY - 10}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.6" letter-spacing="1.2">{month_names[ad.month - 1]}</text>'
                )

    day_labels = (
        f'<text x="74" y="{GY + 1*CELL + 9:.1f}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.6" text-anchor="end">Mon</text>'
        f'<text x="74" y="{GY + 3*CELL + 9:.1f}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.6" text-anchor="end">Wed</text>'
        f'<text x="74" y="{GY + 5*CELL + 9:.1f}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.6" text-anchor="end">Fri</text>'
    )

    best_halo, heat_rects = [], []
    for i, count in enumerate(days):
        wi, di = i // DAYS_COL, i % DAYS_COL
        if wi >= display_weeks:
            continue
        bx, by = GX + wi * CELL, GY + di * CELL
        lvl = level_for(count)
        color = HEAT_PALETTE[lvl]
        if count == best_day and best_day > 0:
            best_halo.append(
                f'<rect x="{bx-1:.1f}" y="{by-1:.1f}" width="{BOX+2:.1f}" height="{BOX+2:.1f}" rx="3" '
                f'fill="{TINT_SOFT}" opacity="0.45" filter="url(#softPeak)">'
                f'<animate attributeName="opacity" values="0.25;0.82;0.25" dur="2.6s" begin="{(i % 7)*0.2:.1f}s" repeatCount="indefinite"/></rect>'
            )
            heat_rects.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{BOX}" height="{BOX}" rx="2.5" fill="#eaf9fb"/>')
        else:
            st = ' stroke="#1f343b" stroke-width="0.6"' if lvl == 0 else ""
            heat_rects.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{BOX}" height="{BOX}" rx="2.5" fill="{color}"{st}/>')

    legend_x = 696
    legend_svg = f'<text x="{legend_x}" y="689.5" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.6" letter-spacing="1.2" text-anchor="end">LESS</text>'
    for li, lc in enumerate(HEAT_PALETTE):
        lstroke = ' stroke="#28434c" stroke-width="0.7"' if li == 0 else ""
        legend_svg += f'<rect x="{legend_x + 7 + li*13}" y="680.5" width="10" height="10" rx="2" fill="{lc}"{lstroke}/>'
    legend_svg += f'<text x="{legend_x + 7 + len(HEAT_PALETTE)*13 + 3}" y="689.5" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.6" letter-spacing="1.2">MORE</text>'

    obs_svg = f'''
    {legend_svg}
    {"".join(month_labels)}
    {day_labels}
    {"".join(best_halo)}
    {"".join(heat_rects)}
    <g clip-path="url(#heatClip)">
      <rect x="0" y="726" width="54" height="106" fill="url(#scanBeam)">
        <animate attributeName="x" from="40" to="840" dur="8s" repeatCount="indefinite"/>
      </rect>
    </g>
    <rect x="84" y="844" width="728" height="34" rx="7" fill="#08171c" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="102" y="865" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.6" letter-spacing="1.1">TOTAL <tspan fill="{TEXT}" font-weight="600">{total:,}</tspan></text>
    <line x1="212" y1="853" x2="212" y2="869" stroke="{HAIRLINE}"/>
    <text x="230" y="865" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.6" letter-spacing="1.1">ACTIVE <tspan fill="{TEXT}" font-weight="600">{active_days}/{total_days}d</tspan></text>
    <line x1="378" y1="853" x2="378" y2="869" stroke="{HAIRLINE}"/>
    <text x="396" y="865" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.6" letter-spacing="1.1">STREAK <tspan fill="{TINT_SOFT}" font-weight="600">{current_streak}d</tspan></text>
    <line x1="516" y1="853" x2="516" y2="869" stroke="{HAIRLINE}"/>
    <text x="534" y="865" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.6" letter-spacing="1.1">LONGEST <tspan fill="{TINT_SOFT}" font-weight="600">{longest_streak}d</tspan></text>
    <line x1="676" y1="853" x2="676" y2="869" stroke="{HAIRLINE}"/>
    <text x="694" y="865" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.6" letter-spacing="1.1">BEST <tspan fill="{TEXT}" font-weight="600">{best_day}</tspan></text>

    <line x1="836" y1="718" x2="836" y2="878" stroke="{HAIRLINE}" stroke-width="1"/>
    {ring_gauge(914, 780, 35, active_pct, TINT, "#162930", 4.5, f"{active_pct}%", "ACTIVE")}
    <text x="914" y="844" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="11.5" font-weight="500" text-anchor="middle">Consistency</text>
    <text x="914" y="860" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9" text-anchor="middle">compounds daily.</text>'''
    parts.append(frosted_panel(36, obs_y, 968, obs_h, "contribution calendar", f"last {display_weeks} weeks", obs_svg))

    # 5. Tech Stack Index
    stk_y, stk_h = 920, 172
    stack_cols = [
        ("Frontend", ["React", "JavaScript", "HTML5", "CSS3", "Responsive UI"], 0.90),
        ("Backend", ["Node.js", "Express", "Python", "REST APIs"], 0.88),
        ("Database", ["MongoDB", "MySQL", "Schema Design"], 0.82),
        ("Tools", ["Git", "GitHub", "VS Code", "Docker"], 0.80),
    ]
    stack_svg = ""
    for ci, (cname, items, pct) in enumerate(stack_cols):
        cx = 36 + ci * 242
        if ci > 0:
            stack_svg += f'<line x1="{cx}" y1="974" x2="{cx}" y2="1074" stroke="{HAIRLINE}" stroke-width="1"/>'
        stack_svg += f'<text x="{cx + 22}" y="988" fill="{TINT_SOFT}" font-family="{FONT_MONO}" font-size="9.6" font-weight="600" letter-spacing="2.2">{esc(cname.upper())}</text>'
        px, py = cx + 22, 1004
        max_right = cx + 224
        for item in items:
            p_svg, pw = frost_pill(px, py, item, font_size=9.8, pad_x=10, h=23)
            if px + pw > max_right and px > cx + 22:
                px = cx + 22
                py += 29
                p_svg, pw = frost_pill(px, py, item, font_size=9.8, pad_x=10, h=23)
            stack_svg += p_svg
            px += pw + 6
        bar_w = 198
        stack_svg += (
            f'<rect x="{cx + 22}" y="1069" width="{bar_w}" height="2.5" rx="1.2" fill="#172d34"/>'
            f'<rect x="{cx + 22}" y="1069" width="{int(bar_w * pct)}" height="2.5" rx="1.2" fill="{TINT}"/>'
        )
    parts.append(frosted_panel(36, stk_y, 968, stk_h, "technical stack", "core tools", stack_svg))

    # 6. Featured Builds — Gallery Off-White Lookbook Print Cards
    prj_y, prj_h = 1114, 256
    projects = [
        ("BUILD 01", "AI Interview Bot", "AI prep platform with live feedback.", "React · Node · MongoDB", -1.4, "#0d2b35"),
        ("BUILD 02", "E-Commerce App", "Storefront with secure checkout.", "React · Node · MongoDB", 0.9, "#112f38"),
        ("BUILD 03", "Task Manager", "Minimal workflow & priority tracker.", "React · Express · MongoDB", -0.7, "#0b2630"),
        ("BUILD 04", "Chat Application", "Real-time auth & socket messaging.", "React · Socket.io · MongoDB", 1.2, "#132934"),
    ]
    proj_svg = ""
    for pi, (code, title, desc, stack, rot, frame_bg) in enumerate(projects):
        px = 54 + pi * (218 + 20)
        py, pw, ph = 1166, 218, 182
        cx_c, cy_c = px + pw / 2, py + ph / 2
        proj_svg += f'''
    <g transform="rotate({rot} {cx_c:.1f} {cy_c:.1f})" filter="url(#printShadow)">
      <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="3" fill="url(#paperCard)"/>
      <rect x="{px + 10}" y="{py + 10}" width="{pw - 20}" height="96" rx="2" fill="{frame_bg}"/>
      <circle cx="{px + pw/2:.1f}" cy="{py + 58}" r="28" fill="none" stroke="{TINT}" stroke-opacity="0.38" stroke-width="1"/>
      <circle cx="{px + pw/2:.1f}" cy="{py + 58}" r="18" fill="none" stroke="{TEXT}" stroke-opacity="0.24" stroke-dasharray="3 3" stroke-width="1"/>
      <text x="{px + pw/2:.1f}" y="{py + 63}" fill="{TEXT}" font-family="{FONT_MONO}" font-size="11" letter-spacing="2" text-anchor="middle">0{pi+1}</text>
      <text x="{px + 18}" y="{py + 26}" fill="{TINT_SOFT}" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.8">{code}</text>
      <text x="{px + pw - 18}" y="{py + 26}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="7.5" text-anchor="end">↗</text>
      <text x="{px + 12}" y="{py + 126}" fill="{INK}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600">{esc(title)}</text>
      <text x="{px + pw - 12}" y="{py + 126}" fill="{INK_MUTED}" font-family="{FONT_MONO}" font-size="7.6" letter-spacing="1.2" text-anchor="end">{code}</text>
      <text x="{px + 12}" y="{py + 144}" fill="{INK_MUTED}" font-family="{FONT_SANS}" font-size="9.8">{esc(desc)}</text>
      <line x1="{px + 12}" y1="{py + 154}" x2="{px + pw - 12}" y2="{py + 154}" stroke="#d3dfe5" stroke-width="0.9"/>
      <text x="{px + 12}" y="{py + 170}" fill="{INK_MUTED}" font-family="{FONT_MONO}" font-size="8.4">{esc(stack)}</text>
    </g>'''
    parts.append(frosted_panel(36, prj_y, 968, prj_h, "featured lookbook", "04 printed sheets", proj_svg))

    # 7. Bottom Split Row
    bot_y, bot_h = 1392, 146

    goals = [
        ("Advanced React Patterns", 0.78),
        ("System Design & Scalability", 0.56),
        ("AI-Powered Web Applications", 0.82),
        ("Open Source Contributions", 0.44),
    ]
    avg_goal_pct = round(100 * sum(p for _, p in goals) / len(goals))
    build_svg = ""
    for gi, (glabel, gpct) in enumerate(goals):
        gy = 1448 + gi * 22
        build_svg += (
            f'<text x="54" y="{gy}" fill="{TEXT_SOFT}" font-family="{FONT_MONO}" font-size="9.8">{esc(glabel)}</text>'
            f'<rect x="252" y="{gy - 6}" width="84" height="3" rx="1.5" fill="#162930"/>'
            f'<rect x="252" y="{gy - 6}" width="{int(84 * gpct)}" height="3" rx="1.5" fill="{TINT}"/>'
            f'<text x="358" y="{gy}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9" text-anchor="end">{int(gpct*100)}%</text>'
        )
    build_svg += f'''
    <line x1="376" y1="1436" x2="376" y2="1526" stroke="{HAIRLINE}" stroke-width="1"/>
    {ring_gauge(442, 1468, 25, avg_goal_pct, TINT, "#162930", 3.8, f"{avg_goal_pct}%", "")}
    <text x="442" y="1508" fill="{TEXT_SOFT}" font-family="{FONT_SANS}" font-size="9.8" font-weight="500" text-anchor="middle">Progress Over</text>
    <text x="442" y="1521" fill="{TEXT_MUTED}" font-family="{FONT_SANS}" font-size="9.5" text-anchor="middle">Perfection</text>'''
    parts.append(frosted_panel(36, bot_y, 474, bot_h, "currently building", "roadmap", build_svg))

    connect_svg = f'''
    <rect x="548" y="1440" width="296" height="25" rx="6" fill="#0c2026" stroke="{HAIRLINE}" stroke-width="1"/>
    {icon_github(559, 1445.5, TEXT, 12.5)}
    <text x="580" y="1456" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.8">GITHUB   <tspan fill="{TEXT}">/Ranjitx000</tspan></text>
    <text x="833" y="1456" fill="{TINT}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="end">↗</text>

    <rect x="548" y="1471" width="296" height="25" rx="6" fill="#0c2026" stroke="{HAIRLINE}" stroke-width="1"/>
    {icon_linkedin(559, 1476.5, TINT_SOFT, 12.5)}
    <text x="580" y="1487" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.8">LINKEDIN <tspan fill="{TEXT}">/ranjit-pawar</tspan></text>
    <text x="833" y="1487" fill="{TINT}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="end">↗</text>

    <rect x="548" y="1502" width="296" height="25" rx="6" fill="#0c2026" stroke="{HAIRLINE}" stroke-width="1"/>
    {icon_mail(559, 1507.5, TEXT_SOFT, 12.5)}
    <text x="580" y="1518" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="9.8">EMAIL    <tspan fill="{TEXT}">ranjitpawar.dev@gmail.com</tspan></text>
    <text x="833" y="1518" fill="{TINT}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="end">↗</text>

    <rect x="862" y="1440" width="124" height="87" rx="9" fill="#0c242b" stroke="{TINT}" stroke-opacity="0.32" stroke-width="1"/>
    <circle cx="924" cy="1461" r="3.6" fill="{TINT}">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <text x="924" y="1482" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="2" text-anchor="middle">OPEN</text>
    <text x="924" y="1498" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.2" letter-spacing="1.2" text-anchor="middle">FOR NEW</text>
    <text x="924" y="1511" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.2" letter-spacing="1.2" text-anchor="middle">OPPORTUNITIES</text>'''
    parts.append(frosted_panel(530, bot_y, 474, bot_h, "contact sheet", "connect", connect_svg))

    # 8. Minimal Studio Footer
    parts.append(f'''
  <g>
    <line x1="36" y1="1568" x2="270" y2="1568" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="{W/2:.0f}" y="1572" fill="{TEXT_SOFT}" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="3.2" text-anchor="middle">CODE  ·  BUILD  ·  LEARN  ·  GROW  ·  REPEAT</text>
    <line x1="770" y1="1568" x2="1004" y2="1568" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="{W/2:.0f}" y="1589" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="2" text-anchor="middle">HANDLE WITH CARE  ·  RANJITX000  ·  2027</text>
  </g>''')

    svg = f'''<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ranjit Ramesh Pawar — Frosted Studio Lookbook Profile">
{defs}
{"".join(parts)}
</svg>
'''
    os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({len(svg):,} bytes) — total={total} streak={current_streak}d longest={longest_streak}d best={best_day}")


if __name__ == "__main__":
    build_svg()
