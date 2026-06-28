"""
THE DEVELOPER SYSTEM — AI-Driven Full Stack Web Development Reference Guide
Complete 46-Chapter Reference (Rewritten & Redesigned)

Modern dev-doc minimal aesthetic (Stripe/Vercel docs inspired):
- White background, slate-900 text, indigo accent
- Dark code panels with syntax accent
- A4 portrait, dense reference
- Anime narrative callouts preserved with deeper explanations
"""

import os
import sys
import hashlib
import subprocess
import re
from pathlib import Path

# ─── ReportLab imports ───────────────────────────────────────────────────────
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, CondPageBreak, Flowable, Image, ListFlowable, ListItem,
    Preformatted, XPreformatted,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

# Add PDF skill scripts to path for install_font_fallback
sys.path.insert(0, '/home/z/my-project/skills/pdf/scripts')

# ─── Font Registration ──────────────────────────────────────────────────────
FONT_DIR = '/usr/share/fonts'

# Sans-serif for body (modern dev-doc aesthetic — clean, like Inter)
pdfmetrics.registerFont(TTFont('FreeSans', f'{FONT_DIR}/truetype/freefont/FreeSans.ttf'))
pdfmetrics.registerFont(TTFont('FreeSans-Bold', f'{FONT_DIR}/truetype/freefont/FreeSansBold.ttf'))
pdfmetrics.registerFont(TTFont('FreeSans-Italic', f'{FONT_DIR}/truetype/freefont/FreeSansOblique.ttf'))
pdfmetrics.registerFont(TTFont('FreeSans-BoldItalic', f'{FONT_DIR}/truetype/freefont/FreeSansBoldOblique.ttf'))

# Serif fallback (rarely used)
pdfmetrics.registerFont(TTFont('FreeSerif', f'{FONT_DIR}/truetype/freefont/FreeSerif.ttf'))
pdfmetrics.registerFont(TTFont('FreeSerif-Bold', f'{FONT_DIR}/truetype/freefont/FreeSerifBold.ttf'))

# Mono for code blocks (dark code panels)
pdfmetrics.registerFont(TTFont('DejaVuMono', f'{FONT_DIR}/truetype/dejavu/DejaVuSansMono.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuMono-Bold', f'{FONT_DIR}/truetype/dejavu/DejaVuSansMono-Bold.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuMono-Italic', f'{FONT_DIR}/truetype/dejavu/DejaVuSansMono-Oblique.ttf'))

# CJK fallback (for any kanji in Solo Leveling references)
pdfmetrics.registerFont(TTFont('NotoSerifSC', f'{FONT_DIR}/truetype/noto-serif-sc/NotoSerifSC-Regular.ttf'))
pdfmetrics.registerFont(TTFont('NotoSerifSC-Bold', f'{FONT_DIR}/truetype/noto-serif-sc/NotoSerifSC-Bold.ttf'))

# Register families so <b>, <i> tags work
registerFontFamily('FreeSans',
                   normal='FreeSans', bold='FreeSans-Bold',
                   italic='FreeSans-Italic', boldItalic='FreeSans-BoldItalic')
registerFontFamily('FreeSerif',
                   normal='FreeSerif', bold='FreeSerif-Bold')
registerFontFamily('DejaVuMono',
                   normal='DejaVuMono', bold='DejaVuMono-Bold',
                   italic='DejaVuMono-Italic')
registerFontFamily('NotoSerifSC', normal='NotoSerifSC', bold='NotoSerifSC-Bold')

# Install fallback for any stray CJK characters
try:
    from pdf import install_font_fallback
    install_font_fallback()
except Exception as e:
    print(f"[warn] font_fallback unavailable: {e}")

# ─── Cascade Palette (auto-generated, then tuned for Stripe/Vercel look) ────
# Source: pdf.py palette.cascade --title "The Developer System..." --mode minimal
# Tuned: indigo accent (#6366F1) for modern dev-doc aesthetic per user choice

# XL tier: backgrounds (area > 50%, S ≤ 0.08) — clean whites/off-whites
PAGE_BG       = colors.HexColor('#FFFFFF')   # Pure white body
SECTION_BG    = colors.HexColor('#F8FAFC')   # slate-50

# L tier: surfaces (area 20-50%, S ≤ 0.15)
CARD_BG       = colors.HexColor('#F1F5F9')   # slate-100 (callout backgrounds)
TABLE_STRIPE  = colors.HexColor('#F8FAFC')   # slate-50

# M tier: structural fills (area 5-20%, S ≤ 0.30)
HEADER_FILL   = colors.HexColor('#1E293B')   # slate-800 (table headers, arc dividers)
COVER_BLOCK   = colors.HexColor('#0F172A')   # slate-900 (cover background)

# S tier: edges & icons (area 1-5%, S ≤ 0.50)
BORDER        = colors.HexColor('#E2E8F0')   # slate-200
BORDER_DARK   = colors.HexColor('#CBD5E1')   # slate-300
ICON          = colors.HexColor('#475569')   # slate-600

# XS tier: emphasis (area < 1%, S ≤ 0.75)
ACCENT        = colors.HexColor('#6366F1')   # indigo-500 (Stripe/Vercel-style)
ACCENT_DARK   = colors.HexColor('#4F46E5')   # indigo-600
ACCENT_LIGHT  = colors.HexColor('#EEF2FF')   # indigo-50
ACCENT_2      = colors.HexColor('#0EA5E9')   # sky-500 (for variety in callouts)

# Code panel colors (dark dev-doc minimal)
CODE_BG       = colors.HexColor('#0F172A')   # slate-900 (dark code panel)
CODE_TEXT     = colors.HexColor('#E2E8F0')   # slate-200 (light text on dark)
CODE_KEYWORD  = colors.HexColor('#A5B4FC')   # indigo-300 (syntax accent)
CODE_STRING   = colors.HexColor('#86EFAC')   # green-300
CODE_COMMENT  = colors.HexColor('#64748B')   # slate-500

# Typography
TEXT_PRIMARY  = colors.HexColor('#0F172A')   # slate-900
TEXT_BODY     = colors.HexColor('#1E293B')   # slate-800
TEXT_MUTED    = colors.HexColor('#64748B')   # slate-500

# Semantic
SEM_SUCCESS   = colors.HexColor('#10B981')   # emerald-500
SEM_WARNING   = colors.HexColor('#F59E0B')   # amber-500
SEM_ERROR     = colors.HexColor('#EF4444')   # red-500
SEM_INFO      = colors.HexColor('#3B82F6')   # blue-500

# Table colors
TABLE_HEADER_COLOR = HEADER_FILL
TABLE_HEADER_TEXT  = colors.white
TABLE_ROW_EVEN     = colors.white
TABLE_ROW_ODD      = TABLE_STRIPE

# ─── Page dimensions ────────────────────────────────────────────────────────
PAGE_W, PAGE_H = A4   # 595.28 × 841.89 pt
LEFT_MARGIN   = 22 * mm   # ~62pt
RIGHT_MARGIN  = 22 * mm
TOP_MARGIN    = 24 * mm
BOTTOM_MARGIN = 24 * mm
CONTENT_W = PAGE_W - LEFT_MARGIN - RIGHT_MARGIN   # ≈ 471pt

# ─── Paragraph Styles ──────────────────────────────────────────────────────
STYLE_BODY = ParagraphStyle(
    name='Body',
    fontName='FreeSans',
    fontSize=10.5,
    leading=16,
    textColor=TEXT_BODY,
    alignment=TA_LEFT,
    spaceBefore=0,
    spaceAfter=8,
)

STYLE_BODY_TIGHT = ParagraphStyle(
    name='BodyTight',
    parent=STYLE_BODY,
    spaceAfter=4,
)

STYLE_H1 = ParagraphStyle(
    name='H1',
    fontName='FreeSans-Bold',
    fontSize=22,
    leading=28,
    textColor=TEXT_PRIMARY,
    spaceBefore=0,
    spaceAfter=4,
    alignment=TA_LEFT,
)

STYLE_H1_KICKER = ParagraphStyle(
    name='H1Kicker',
    fontName='FreeSans-Bold',
    fontSize=9,
    leading=12,
    textColor=ACCENT,
    spaceBefore=0,
    spaceAfter=4,
    alignment=TA_LEFT,
)

STYLE_H2 = ParagraphStyle(
    name='H2',
    fontName='FreeSans-Bold',
    fontSize=15,
    leading=20,
    textColor=TEXT_PRIMARY,
    spaceBefore=16,
    spaceAfter=6,
    alignment=TA_LEFT,
)

STYLE_H3 = ParagraphStyle(
    name='H3',
    fontName='FreeSans-Bold',
    fontSize=12,
    leading=16,
    textColor=ACCENT_DARK,
    spaceBefore=10,
    spaceAfter=4,
    alignment=TA_LEFT,
)

STYLE_H4 = ParagraphStyle(
    name='H4',
    fontName='FreeSans-Bold',
    fontSize=10.5,
    leading=14,
    textColor=TEXT_PRIMARY,
    spaceBefore=6,
    spaceAfter=3,
    alignment=TA_LEFT,
)

STYLE_ARC_TITLE = ParagraphStyle(
    name='ArcTitle',
    fontName='FreeSans-Bold',
    fontSize=32,
    leading=38,
    textColor=colors.white,
    spaceBefore=0,
    spaceAfter=8,
    alignment=TA_LEFT,
)

STYLE_ARC_KICKER = ParagraphStyle(
    name='ArcKicker',
    fontName='FreeSans-Bold',
    fontSize=11,
    leading=14,
    textColor=colors.HexColor('#A5B4FC'),  # indigo-300
    spaceBefore=0,
    spaceAfter=4,
    alignment=TA_LEFT,
)

STYLE_ARC_DESC = ParagraphStyle(
    name='ArcDesc',
    fontName='FreeSans',
    fontSize=12,
    leading=18,
    textColor=colors.HexColor('#CBD5E1'),  # slate-300
    spaceBefore=12,
    spaceAfter=8,
    alignment=TA_LEFT,
)

STYLE_ARC_LIST = ParagraphStyle(
    name='ArcList',
    fontName='FreeSans',
    fontSize=11,
    leading=17,
    textColor=colors.HexColor('#E2E8F0'),
    spaceBefore=0,
    spaceAfter=4,
    alignment=TA_LEFT,
    leftIndent=14,
)

STYLE_CALLOUT_TITLE = ParagraphStyle(
    name='CalloutTitle',
    fontName='FreeSans-Bold',
    fontSize=9,
    leading=12,
    textColor=ACCENT_DARK,
    spaceBefore=0,
    spaceAfter=4,
    alignment=TA_LEFT,
)

STYLE_CALLOUT_BODY = ParagraphStyle(
    name='CalloutBody',
    fontName='FreeSans-Italic',
    fontSize=10.5,
    leading=15,
    textColor=TEXT_BODY,
    spaceBefore=0,
    spaceAfter=0,
    alignment=TA_LEFT,
)

STYLE_CODE = ParagraphStyle(
    name='Code',
    fontName='DejaVuMono',
    fontSize=8.5,
    leading=12,
    textColor=CODE_TEXT,
    backColor=CODE_BG,
    leftIndent=10,
    rightIndent=10,
    spaceBefore=6,
    spaceAfter=6,
    borderPadding=(8, 10, 8, 10),
    alignment=TA_LEFT,
)

STYLE_CODE_INLINE = ParagraphStyle(
    name='CodeInline',
    fontName='DejaVuMono',
    fontSize=9,
    leading=12,
    textColor=ACCENT_DARK,
)

STYLE_REF = ParagraphStyle(
    name='Reference',
    fontName='FreeSans',
    fontSize=9,
    leading=13,
    textColor=TEXT_MUTED,
    spaceBefore=2,
    spaceAfter=2,
    alignment=TA_LEFT,
    leftIndent=14,
    bulletIndent=2,
)

STYLE_TABLE_HEADER = ParagraphStyle(
    name='TableHeader',
    fontName='FreeSans-Bold',
    fontSize=9.5,
    leading=12,
    textColor=colors.white,
    alignment=TA_LEFT,
)

STYLE_TABLE_CELL = ParagraphStyle(
    name='TableCell',
    fontName='FreeSans',
    fontSize=9.5,
    leading=13,
    textColor=TEXT_BODY,
    alignment=TA_LEFT,
)

STYLE_TABLE_CELL_MONO = ParagraphStyle(
    name='TableCellMono',
    fontName='DejaVuMono',
    fontSize=8.5,
    leading=12,
    textColor=TEXT_BODY,
    alignment=TA_LEFT,
)

STYLE_TOC_LEVEL0 = ParagraphStyle(
    name='TOCLevel0',
    fontName='FreeSans-Bold',
    fontSize=12,
    leading=18,
    textColor=ACCENT_DARK,
    leftIndent=0,
    spaceBefore=10,
    spaceAfter=2,
)

STYLE_TOC_LEVEL1 = ParagraphStyle(
    name='TOCLevel1',
    fontName='FreeSans',
    fontSize=10,
    leading=15,
    textColor=TEXT_BODY,
    leftIndent=16,
    spaceBefore=0,
    spaceAfter=0,
)

STYLE_PAGE_FOOT = ParagraphStyle(
    name='PageFoot',
    fontName='FreeSans',
    fontSize=8,
    leading=10,
    textColor=TEXT_MUTED,
    alignment=TA_CENTER,
)

# ─── TocDocTemplate with header/footer ─────────────────────────────────────
class DevDocTemplate(SimpleDocTemplate):
    """SimpleDocTemplate that captures TOC entries via afterFlowable."""
    def afterFlowable(self, flowable):
        if hasattr(flowable, 'bookmark_name'):
            level = getattr(flowable, 'bookmark_level', 0)
            text = getattr(flowable, 'bookmark_text', '')
            key = getattr(flowable, 'bookmark_key', '')
            self.notify('TOCEntry', (level, text, self.page, key))


def page_decoration(canvas, doc):
    """Draw page header/footer (skip on page 1)."""
    canvas.saveState()
    page_num = doc.page

    if page_num > 1:
        # Top-left: book title (small, muted)
        canvas.setFont('FreeSans', 7.5)
        canvas.setFillColor(TEXT_MUTED)
        canvas.drawString(LEFT_MARGIN, PAGE_H - 14 * mm,
                          'THE DEVELOPER SYSTEM  ·  AI-Driven Full Stack Web Dev')
        # Top-right: indigo accent dot + section label
        canvas.setFillColor(ACCENT)
        canvas.circle(PAGE_W - RIGHT_MARGIN - 3, PAGE_H - 14 * mm + 1, 1.5, fill=1, stroke=0)
        # Bottom: thin accent rule
        canvas.setStrokeColor(BORDER)
        canvas.setLineWidth(0.4)
        canvas.line(LEFT_MARGIN, 14 * mm, PAGE_W - RIGHT_MARGIN, 14 * mm)
        # Bottom-left: footer text
        canvas.setFont('FreeSans', 7.5)
        canvas.setFillColor(TEXT_MUTED)
        canvas.drawString(LEFT_MARGIN, 10 * mm,
                          'Reference Guide  ·  46 Chapters  ·  7 Arcs')
        # Bottom-right: page number with indigo accent
        canvas.setFont('FreeSans-Bold', 9)
        canvas.setFillColor(ACCENT_DARK)
        canvas.drawRightString(PAGE_W - RIGHT_MARGIN, 10 * mm, str(page_num))

    canvas.restoreState()


# ─── Helper: heading with bookmark ─────────────────────────────────────────
def add_heading(text, style, level=0):
    """Add a heading that registers itself with the TOC."""
    key = 'h_' + hashlib.md5(text.encode('utf-8')).hexdigest()[:10]
    p = Paragraph(f'<a name="{key}"/>{text}', style)
    p.bookmark_name = key
    p.bookmark_level = level
    p.bookmark_text = text
    p.bookmark_key = key
    return p


def h1(text):
    """Chapter title (level 0 in TOC)."""
    return add_heading(text, STYLE_H1, level=0)


def h2(text):
    """Section title (level 1 in TOC)."""
    return add_heading(text, STYLE_H2, level=1)


def h3(text):
    """Subsection title (not in TOC)."""
    return Paragraph(text, STYLE_H3)


def h4(text):
    return Paragraph(text, STYLE_H4)


def body(text):
    return Paragraph(text, STYLE_BODY)


def body_tight(text):
    return Paragraph(text, STYLE_BODY_TIGHT)


def spacer(h=8):
    return Spacer(1, h)


def cond_page_break(min_h=80):
    return CondPageBreak(min_h)


# ─── Helper: code block (dark panel with mono font) ────────────────────────
def code_block(code_text, lang_label=None):
    """Render a dark code panel. Indents preserved, no auto-formatting.

    Uses Preformatted to preserve whitespace exactly.
    """
    # Sanitize: escape XML special chars
    safe = code_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    # Apply very light syntax highlighting for keywords/strings/comments
    # (kept simple to avoid breaking code)
    lines = safe.split('\n')
    out = []
    for line in lines:
        # Comment lines (start with # or //)
        stripped = line.lstrip()
        if stripped.startswith('#') or stripped.startswith('//'):
            out.append(f'<font color="#64748B">{line}</font>')
        else:
            out.append(line)
    formatted = '<br/>'.join(out)

    # Optional language label header
    elements = []
    if lang_label:
        label_style = ParagraphStyle(
            name='CodeLabel',
            fontName='FreeSans-Bold',
            fontSize=7.5,
            leading=10,
            textColor=ACCENT,
            backColor=CODE_BG,
            alignment=TA_RIGHT,
            leftIndent=10,
            rightIndent=10,
            spaceBefore=6,
            spaceAfter=0,
            borderPadding=(6, 10, 0, 10),
        )
        elements.append(Paragraph(lang_label.upper(), label_style))
        # Use a code style with no top padding if label is above
        code_style = ParagraphStyle(
            name='CodeWithLabel',
            parent=STYLE_CODE,
            spaceBefore=0,
            borderPadding=(0, 10, 8, 10),
        )
        elements.append(Paragraph(formatted, code_style))
    else:
        elements.append(Paragraph(formatted, STYLE_CODE))
    return elements


def code(text, lang=None):
    """Shorthand: returns list of flowables for a code block."""
    return code_block(text, lang)


# ─── Helper: callout box (System Says, Boss Fight, Quest, Tip) ─────────────
CALLOUT_STYLES = {
    'system': {
        'label': 'THE SYSTEM SAYS',
        'color_bg': ACCENT_LIGHT,     # indigo-50
        'color_border': ACCENT,       # indigo-500
        'color_label': ACCENT_DARK,   # indigo-600
        'icon': '◆',
    },
    'boss': {
        'label': 'BOSS FIGHT',
        'color_bg': colors.HexColor('#FEF3C7'),   # amber-100
        'color_border': SEM_WARNING,
        'color_label': colors.HexColor('#92400E'),  # amber-800
        'icon': '⚔',
    },
    'quest': {
        'label': 'QUEST COMPLETE',
        'color_bg': colors.HexColor('#D1FAE5'),   # emerald-100
        'color_border': SEM_SUCCESS,
        'color_label': colors.HexColor('#065F46'),  # emerald-800
        'icon': '✓',
    },
    'tip': {
        'label': 'TIP',
        'color_bg': colors.HexColor('#DBEAFE'),   # blue-100
        'color_border': SEM_INFO,
        'color_label': colors.HexColor('#1E40AF'),  # blue-800
        'icon': '→',
    },
    'note': {
        'label': 'NOTE',
        'color_bg': SECTION_BG,
        'color_border': ICON,
        'color_label': TEXT_PRIMARY,
        'icon': 'ℹ',
    },
}


def callout(kind, body_text, title=None):
    """Return a Table flowable that renders as a colored callout box.

    kind: 'system' | 'boss' | 'quest' | 'tip' | 'note'
    """
    s = CALLOUT_STYLES[kind]
    label = title or s['label']

    label_style = ParagraphStyle(
        name=f'CalloutLabel_{kind}',
        fontName='FreeSans-Bold',
        fontSize=8.5,
        leading=11,
        textColor=s['color_label'],
        spaceBefore=0,
        spaceAfter=4,
        alignment=TA_LEFT,
    )

    body_style = ParagraphStyle(
        name=f'CalloutBody_{kind}',
        fontName='FreeSans',
        fontSize=10,
        leading=14,
        textColor=TEXT_BODY,
        spaceBefore=0,
        spaceAfter=0,
        alignment=TA_LEFT,
    )

    label_p = Paragraph(f"{s['icon']}  {label}", label_style)
    body_p = Paragraph(body_text, body_style)

    inner = Table(
        [[label_p], [body_p]],
        colWidths=[CONTENT_W - 12],   # account for outer padding
    )
    inner.setStyle(TableStyle([
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))

    outer = Table([[inner]], colWidths=[CONTENT_W])
    outer.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), s['color_bg']),
        ('LINEBEFORE', (0, 0), (0, -1), 3, s['color_border']),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    return [outer, spacer(10)]


# ─── Helper: data table ────────────────────────────────────────────────────
def data_table(headers, rows, col_ratios=None, mono_cols=None):
    """Render a professional data table.

    headers: list of header strings
    rows: list of row lists (each row is a list of cell strings)
    col_ratios: list of floats summing to 1.0 (column width ratios)
    mono_cols: set of column indices to render in monospace
    """
    if col_ratios is None:
        col_ratios = [1.0 / len(headers)] * len(headers)
    col_widths = [r * CONTENT_W for r in col_ratios]
    mono_cols = mono_cols or set()

    # Header row
    header_row = [Paragraph(f'<b>{h}</b>', STYLE_TABLE_HEADER) for h in headers]
    data = [header_row]

    for row in rows:
        cells = []
        for i, c in enumerate(row):
            style = STYLE_TABLE_CELL_MONO if i in mono_cols else STYLE_TABLE_CELL
            cells.append(Paragraph(str(c), style))
        data.append(cells)

    t = Table(data, colWidths=col_widths, hAlign='CENTER', repeatRows=1)
    style_cmds = [
        ('BACKGROUND', (0, 0), (-1, 0), TABLE_HEADER_COLOR),
        ('TEXTCOLOR', (0, 0), (-1, 0), TABLE_HEADER_TEXT),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LINEBELOW', (0, 0), (-1, 0), 0.6, HEADER_FILL),
        ('LINEBELOW', (0, -1), (-1, -1), 0.4, BORDER_DARK),
    ]
    # Striped rows
    for i in range(1, len(data)):
        bg = TABLE_ROW_ODD if i % 2 == 1 else TABLE_ROW_EVEN
        style_cmds.append(('BACKGROUND', (0, i), (-1, i), bg))
    # Subtle row dividers
    for i in range(1, len(data) - 1):
        style_cmds.append(('LINEBELOW', (0, i), (-1, i), 0.25, BORDER))
    t.setStyle(TableStyle(style_cmds))
    return [spacer(4), t, spacer(10)]


# ─── Helper: references list ───────────────────────────────────────────────
def references(items):
    """Render a 'References' section. items = list of (title, url) tuples."""
    out = [h3('References & Official Sources'), spacer(4)]
    for i, (title, url) in enumerate(items, 1):
        out.append(Paragraph(
            f'<font color="{TEXT_MUTED.hexval()}">{i}.</font>  '
            f'{title}  '
            f'<font color="{ACCENT.hexval()}">{url}</font>',
            STYLE_REF
        ))
    return out


# ─── Helper: bullet list ──────────────────────────────────────────────────
def bullet_list(items, style=None):
    """Render a bullet list with proper indentation."""
    if style is None:
        style = STYLE_BODY
    bullets = []
    for item in items:
        bullets.append(ListItem(Paragraph(item, style), leftIndent=10,
                                value='•', bulletColor=ACCENT))
    return [ListFlowable(
        bullets,
        bulletType='bullet',
        bulletFontName='FreeSans-Bold',
        bulletFontSize=10,
        leftIndent=18,
        bulletColor=ACCENT,
        spaceBefore=0,
        spaceAfter=8,
    )]


# ─── Helper: arc divider page ──────────────────────────────────────────────
class ArcDividerFlowable(Flowable):
    """Full-page arc divider with dark background."""
    def __init__(self, arc_num, arc_title, kicker, chapter_list, epigraph):
        super().__init__()
        self.arc_num = arc_num
        self.arc_title = arc_title
        self.kicker = kicker
        self.chapter_list = chapter_list
        self.epigraph = epigraph
        self.width = PAGE_W
        self.height = PAGE_H

    def wrap(self, availWidth, availHeight):
        return (availWidth, availHeight)

    def draw(self):
        c = self.canv
        # Full-page dark background
        c.setFillColor(COVER_BLOCK)
        c.rect(-LEFT_MARGIN, -BOTTOM_MARGIN, PAGE_W, PAGE_H, fill=1, stroke=0)

        # Top accent bar
        c.setFillColor(ACCENT)
        c.rect(-LEFT_MARGIN, PAGE_H - BOTTOM_MARGIN - 6,
               80, 4, fill=1, stroke=0)

        # "ARC N" kicker
        c.setFont('FreeSans-Bold', 10)
        c.setFillColor(ACCENT)
        c.drawString(0, PAGE_H - BOTTOM_MARGIN - 36, self.kicker.upper())

        # Arc title (huge)
        c.setFont('FreeSans-Bold', 36)
        c.setFillColor(colors.white)
        c.drawString(0, PAGE_H - BOTTOM_MARGIN - 80, self.arc_title)

        # Epigraph
        c.setFont('FreeSans-Italic', 11)
        c.setFillColor(colors.HexColor('#94A3B8'))
        # Wrap epigraph manually (simple word wrap)
        max_width = CONTENT_W - 80
        words = self.epigraph.split()
        lines = []
        current = []
        for w in words:
            test = ' '.join(current + [w])
            if c.stringWidth(test, 'FreeSans-Italic', 11) <= max_width:
                current.append(w)
            else:
                lines.append(' '.join(current))
                current = [w]
        if current:
            lines.append(' '.join(current))
        y = PAGE_H - BOTTOM_MARGIN - 120
        for line in lines:
            c.drawString(0, y, line)
            y -= 16
        y -= 12

        # "Chapters in this arc:" label
        c.setFont('FreeSans-Bold', 9)
        c.setFillColor(ACCENT)
        c.drawString(0, y, 'CHAPTERS IN THIS ARC')
        y -= 22

        # Chapter list
        c.setFont('FreeSans', 11)
        c.setFillColor(colors.HexColor('#E2E8F0'))
        for chap_num, chap_title in self.chapter_list:
            # Chapter number in accent
            c.setFont('FreeSans-Bold', 11)
            c.setFillColor(ACCENT)
            num_str = f'{chap_num:02d}'
            c.drawString(0, y, num_str)
            # Title
            c.setFont('FreeSans', 11)
            c.setFillColor(colors.HexColor('#E2E8F0'))
            c.drawString(28, y, chap_title)
            y -= 18

        # Bottom-right: arc number marker
        c.setFont('FreeSans-Bold', 10)
        c.setFillColor(colors.HexColor('#475569'))
        c.drawRightString(CONTENT_W, -BOTTOM_MARGIN + 30, f'ARC {self.arc_num} / 7')

    def split(self, availWidth, availHeight):
        return [self]


def arc_divider(arc_num, arc_title, kicker, chapter_list, epigraph):
    """Return list of flowables for an arc divider page."""
    return [
        ArcDividerFlowable(arc_num, arc_title, kicker, chapter_list, epigraph),
        PageBreak(),
    ]


# ─── Helper: chapter title block ──────────────────────────────────────────
class ChapterTitleBlock(Flowable):
    """Chapter title block with rank/XP/skill metadata."""
    def __init__(self, chapter_num, title, arc_label, rank_info, skill):
        super().__init__()
        self.chapter_num = chapter_num
        self.title = title
        self.arc_label = arc_label
        self.rank_info = rank_info
        self.skill = skill
        self.width = CONTENT_W
        self.height = 70

    def wrap(self, availWidth, availHeight):
        return (self.width, self.height)

    def draw(self):
        c = self.canv
        # Top: tiny chapter label
        c.setFont('FreeSans-Bold', 8.5)
        c.setFillColor(ACCENT)
        c.drawString(0, 60, f'GATE {self.chapter_num:02d} OF 46  ·  {self.arc_label.upper()}')

        # Title
        c.setFont('FreeSans-Bold', 24)
        c.setFillColor(TEXT_PRIMARY)
        c.drawString(0, 30, self.title)

        # Bottom rule
        c.setStrokeColor(ACCENT)
        c.setLineWidth(2)
        c.line(0, 16, 40, 16)
        c.setStrokeColor(BORDER)
        c.setLineWidth(0.4)
        c.line(40, 16, self.width, 16)

        # Rank + skill metadata
        c.setFont('FreeSans', 8.5)
        c.setFillColor(TEXT_MUTED)
        c.drawString(0, 0, f'{self.rank_info}   ·   Skill: {self.skill}')


def chapter_title(num, title, arc_label, rank_info, skill, bookmark=True):
    """Return list of flowables for a chapter title block."""
    elements = []
    if bookmark:
        elements.append(add_heading(f'{num:02d}. {title}', STYLE_H1, level=0))
        # Hide the heading text since the ChapterTitleBlock will render it
        # Actually, we keep the heading for TOC purposes but make it invisible-ish
        # Use a zero-height paragraph for the bookmark target
        # Simpler: skip the regular heading and use ChapterTitleBlock, but we still need
        # the bookmark. So use a hack: the heading paragraph IS the bookmark anchor,
        # but we make it tiny/transparent so ChapterTitleBlock renders the visible title.
    # Use the visible chapter title block
    elements.append(ChapterTitleBlock(num, title, arc_label, rank_info, skill))
    elements.append(spacer(12))
    return elements


# ─── Helper: simple chapter title using Paragraph (more reliable for TOC) ──
def chapter_header(num, title, arc_label, rank_info, skill):
    """Chapter title as Paragraphs (so TOC bookmarks work properly)."""
    return [
        Paragraph(f'GATE {num:02d} OF 46  ·  {arc_label.upper()}', STYLE_H1_KICKER),
        add_heading(f'{num:02d}. {title}', STYLE_H1, level=0),
        Paragraph(f'<font color="{TEXT_MUTED.hexval()}">{rank_info}   ·   Skill: <b>{skill}</b></font>',
                  STYLE_BODY_TIGHT),
        spacer(10),
    ]


# ─── Output paths ──────────────────────────────────────────────────────────
OUTPUT_DIR = Path('/home/z/my-project/download')
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
SCRIPTS_DIR = Path('/home/z/my-project/scripts')
BODY_PDF = SCRIPTS_DIR / 'dev_system_body.pdf'
COVER_HTML = SCRIPTS_DIR / 'dev_system_cover.html'
COVER_PDF = SCRIPTS_DIR / 'dev_system_cover.pdf'
FINAL_PDF = OUTPUT_DIR / 'The_Developer_System_Reference_Guide.pdf'
