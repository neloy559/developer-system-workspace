"""
Main build script — assembles all 46 chapters + cover + TOC into final PDF.
"""

import os
import sys
import subprocess
from pathlib import Path

# Add scripts dir to path
sys.path.insert(0, '/home/z/my-project/scripts')

# Import base + chapter content
from dev_system_pdf import (
    DevDocTemplate, page_decoration, arc_divider,
    chapter_header, h1, h2, h3, body, spacer, code, callout,
    data_table, references, PageBreak,
    STYLE_H1, STYLE_H2, STYLE_TOC_LEVEL0, STYLE_TOC_LEVEL1,
    TABLE_HEADER_COLOR, TABLE_ROW_EVEN, TABLE_ROW_ODD,
    ACCENT, ACCENT_DARK, COVER_BLOCK, TEXT_PRIMARY, TEXT_MUTED,
    BODY_PDF, COVER_HTML, COVER_PDF, FINAL_PDF,
    LEFT_MARGIN, RIGHT_MARGIN, TOP_MARGIN, BOTTOM_MARGIN, CONTENT_W,
    PAGE_W, PAGE_H,
)
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT

# Import all chapter functions
from chapters_01_10 import (
    chapter_01_html_css, chapter_02_javascript, chapter_03_react,
    chapter_04_nextjs, chapter_05_typescript, chapter_06_nodejs,
    chapter_07_databases, chapter_08_auth, chapter_09_api_design,
    chapter_10_git,
)
from chapters_11_20 import (
    chapter_11_docker, chapter_12_linux, chapter_13_networking,
    chapter_14_dns_cdn, chapter_15_hosting, chapter_16_shell,
    chapter_17_cloudflare, chapter_18_python, chapter_19_oop,
    chapter_20_dsa,
)
from chapters_21_30 import (
    chapter_21_design_patterns, chapter_22_fp, chapter_23_system_design,
    chapter_24_tech_writing, chapter_25_testing, chapter_26_cicd,
    chapter_27_kubernetes, chapter_28_terraform, chapter_29_monitoring,
    chapter_30_message_queues,
)
from chapters_31_40 import (
    chapter_31_grpc, chapter_32_serverless, chapter_33_microservices,
    chapter_34_pentest, chapter_35_crypto, chapter_36_oauth,
    chapter_37_llm, chapter_38_mlops, chapter_39_computer_vision,
    chapter_40_nlp,
)
from chapters_41_46 import (
    chapter_41_react_native, chapter_42_n8n, chapter_43_agile,
    chapter_44_devops_culture, chapter_45_portfolio, chapter_46_capstone,
)


# ─── Arc metadata ──────────────────────────────────────────────────────────
ARCS = [
    {
        'num': 1, 'title': 'The Awakening',
        'kicker': 'Arc 1 of 7',
        'epigraph': '"The journey of a thousand gates begins with a single line of code." — The Developer System',
        'chapters': [
            (1, 'HTML & CSS Fundamentals'),
            (2, 'JavaScript Fundamentals'),
            (3, 'React Fundamentals'),
            (4, 'Next.js Full Stack'),
            (5, 'TypeScript Fundamentals'),
        ],
    },
    {
        'num': 2, 'title': 'The Shadow Army',
        'kicker': 'Arc 2 of 7',
        'epigraph': '"The frontend is the face. The backend is the brain. Together they command the army." — The Developer System',
        'chapters': [
            (6, 'Node.js Backend'),
            (7, 'Databases'),
            (8, 'Authentication'),
            (9, 'API Design'),
        ],
    },
    {
        'num': 3, 'title': 'Demon Slayer Corps',
        'kicker': 'Arc 3 of 7',
        'epigraph': '"Master the terrain — version control, containers, the network itself. The slayer who knows the land wins every battle." — The System',
        'chapters': [
            (10, 'Git & Version Control'),
            (11, 'Docker Containerization'),
            (12, 'Linux Fundamentals'),
            (13, 'Networking'),
            (14, 'DNS & CDN'),
            (15, 'Hosting & Deployment'),
            (16, 'Shell Scripting'),
            (17, 'Cloudflare'),
        ],
    },
    {
        'num': 4, 'title': 'The Monarchs',
        'kicker': 'Arc 4 of 7',
        'epigraph': '"Beyond implementation lies design. Beyond code lies architecture. The Monarchs command not just code, but thought." — The Developer System',
        'chapters': [
            (18, 'Python Fundamentals'),
            (19, 'Object-Oriented Programming'),
            (20, 'Data Structures & Algorithms'),
            (21, 'Design Patterns'),
            (22, 'Functional Programming'),
            (23, 'System Design'),
            (24, 'Technical Writing'),
        ],
    },
    {
        'num': 5, 'title': 'Jujutsu Corps',
        'kicker': 'Arc 5 of 7',
        'epigraph': '"Quality is not an act, it is a habit. The Jujutsu sorcerer verifies every technique before deploying it." — The Developer System',
        'chapters': [
            (25, 'Testing'),
            (26, 'CI/CD Pipelines'),
            (27, 'Kubernetes'),
            (28, 'Terraform'),
            (29, 'Monitoring & Observability'),
        ],
    },
    {
        'num': 6, 'title': 'Kaiju Defense',
        'kicker': 'Arc 6 of 7',
        'epigraph': '"When the Kaiju come — sudden traffic spikes, security attacks, data corruption — your defenses must already be in place." — The Developer System',
        'chapters': [
            (30, 'Message Queues'),
            (31, 'gRPC & Protocol Buffers'),
            (32, 'Serverless Architecture'),
            (33, 'Microservices'),
            (34, 'Penetration Testing'),
            (35, 'Encryption & Cryptography'),
            (36, 'OAuth 2.0 Deep Dive'),
        ],
    },
    {
        'num': 7, 'title': 'Shadow Throne',
        'kicker': 'Arc 7 of 7 — Final',
        'epigraph': '"The throne is earned, not given. AI, mobile, automation, culture, portfolio — these are the powers of the Monarch." — The Developer System',
        'chapters': [
            (37, 'LLM Fine-tuning'),
            (38, 'MLOps'),
            (39, 'Computer Vision'),
            (40, 'Natural Language Processing'),
            (41, 'React Native Mobile'),
            (42, 'n8n Automation'),
            (43, 'Agile & Scrum'),
            (44, 'DevOps Culture'),
            (45, 'Portfolio Building'),
            (46, 'Capstone Project — The Final Battle'),
        ],
    },
]


# ─── Build Table of Contents ───────────────────────────────────────────────
def build_toc():
    """Build the master TOC with arc-level and chapter-level entries."""
    elements = []

    # TOC heading
    toc_title_style = ParagraphStyle(
        name='TOCTitle',
        fontName='FreeSans-Bold',
        fontSize=26,
        leading=32,
        textColor=TEXT_PRIMARY,
        spaceBefore=0,
        spaceAfter=4,
        alignment=TA_LEFT,
    )
    toc_kicker_style = ParagraphStyle(
        name='TOCKicker',
        fontName='FreeSans-Bold',
        fontSize=9,
        leading=12,
        textColor=ACCENT,
        spaceBefore=0,
        spaceAfter=4,
        alignment=TA_LEFT,
    )

    elements.append(Paragraph('TABLE OF CONTENTS', toc_kicker_style))
    elements.append(Paragraph('The Developer System', toc_title_style))
    elements.append(Paragraph(
        '<font color="%s">A complete 46-chapter reference guide across 7 arcs.</font>' % TEXT_MUTED.hexval(),
        ParagraphStyle(name='TOCSub', fontName='FreeSans', fontSize=11, leading=16,
                       textColor=TEXT_MUTED, spaceAfter=20)
    ))

    # Configure the auto-generated TOC
    toc = TableOfContents()
    toc.levelStyles = [STYLE_TOC_LEVEL0, STYLE_TOC_LEVEL1]
    # Set dot leader
    toc.dotsMinLevel = 0

    elements.append(toc)
    elements.append(PageBreak())

    return elements


# ─── Build all chapter content ─────────────────────────────────────────────
def build_all_chapters():
    """Iterate through all 7 arcs and 46 chapters, building the story."""
    story = []

    # All chapter functions in order
    chapter_funcs = [
        chapter_01_html_css, chapter_02_javascript, chapter_03_react,
        chapter_04_nextjs, chapter_05_typescript,
        chapter_06_nodejs, chapter_07_databases, chapter_08_auth,
        chapter_09_api_design, chapter_10_git,
        chapter_11_docker, chapter_12_linux, chapter_13_networking,
        chapter_14_dns_cdn, chapter_15_hosting, chapter_16_shell,
        chapter_17_cloudflare,
        chapter_18_python, chapter_19_oop, chapter_20_dsa,
        chapter_21_design_patterns, chapter_22_fp, chapter_23_system_design,
        chapter_24_tech_writing,
        chapter_25_testing, chapter_26_cicd, chapter_27_kubernetes,
        chapter_28_terraform, chapter_29_monitoring, chapter_30_message_queues,
        chapter_31_grpc, chapter_32_serverless, chapter_33_microservices,
        chapter_34_pentest, chapter_35_crypto, chapter_36_oauth,
        chapter_37_llm, chapter_38_mlops, chapter_39_computer_vision,
        chapter_40_nlp,
        chapter_41_react_native, chapter_42_n8n, chapter_43_agile,
        chapter_44_devops_culture, chapter_45_portfolio, chapter_46_capstone,
    ]

    assert len(chapter_funcs) == 46, f"Expected 46 chapters, got {len(chapter_funcs)}"

    chapter_idx = 0
    for arc in ARCS:
        # Arc divider page
        story.extend(arc_divider(
            arc_num=arc['num'],
            arc_title=arc['title'],
            kicker=arc['kicker'],
            chapter_list=arc['chapters'],
            epigraph=arc['epigraph'],
        ))

        # All chapters in this arc
        for _ in arc['chapters']:
            story.extend(chapter_funcs[chapter_idx]())
            chapter_idx += 1

    return story


# ─── Build body PDF (no cover) ────────────────────────────────────────────
def build_body_pdf():
    """Build the body PDF with TOC and all chapters."""
    print(f"[build] Generating body PDF: {BODY_PDF}")

    doc = DevDocTemplate(
        str(BODY_PDF),
        pagesize=A4,
        leftMargin=LEFT_MARGIN,
        rightMargin=RIGHT_MARGIN,
        topMargin=TOP_MARGIN,
        bottomMargin=BOTTOM_MARGIN,
        title="The Developer System: AI-Driven Full Stack Web Development Reference Guide",
        author="Z.ai",
        subject="Complete 46-chapter developer reference guide",
        creator="Z.ai",
    )

    story = []
    # 1. Table of Contents
    story.extend(build_toc())
    # 2. All chapters with arc dividers
    story.extend(build_all_chapters())

    doc.multiBuild(story, onFirstPage=page_decoration, onLaterPages=page_decoration)
    print(f"[build] Body PDF complete: {BODY_PDF} ({os.path.getsize(BODY_PDF) / 1024:.0f} KB)")


# ─── Render cover HTML to PDF ─────────────────────────────────────────────
def render_cover_pdf():
    """Render the cover HTML to PDF via html2poster.js."""
    print(f"[cover] Rendering cover: {COVER_HTML} -> {COVER_PDF}")
    scripts_dir = '/home/z/my-project/skills/pdf/scripts'

    # Run html2poster.js with A4 width (794px = 210mm @ 96dpi)
    cmd = [
        'node', f'{scripts_dir}/html2poster.js',
        str(COVER_HTML),
        '--output', str(COVER_PDF),
        '--width', '794px',
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=str(COVER_HTML.parent))
    if result.returncode != 0:
        print(f"[cover] ERROR: {result.stderr}")
        return False
    print(f"[cover] Cover PDF complete: {COVER_PDF} ({os.path.getsize(COVER_PDF) / 1024:.0f} KB)")
    return True


# ─── Merge cover + body into final PDF ────────────────────────────────────
def merge_cover_and_body():
    """Merge cover.pdf + body.pdf -> final.pdf using pypdf."""
    print(f"[merge] Merging cover + body -> {FINAL_PDF}")

    from pypdf import PdfReader, PdfWriter

    A4_W, A4_H = 595.28, 841.89

    def normalize_page_to_a4(page):
        """Force every page to exact A4 dimensions for size consistency."""
        box = page.mediabox
        w, h = float(box.width), float(box.height)
        # Always normalize if off by more than 0.3pt
        if abs(w - A4_W) > 0.3 or abs(h - A4_H) > 0.3:
            page.scale_to(A4_W, A4_H)
        # Also set the mediabox explicitly to the canonical A4 size
        page.mediabox.lower_left = (0, 0)
        page.mediabox.upper_right = (A4_W, A4_H)
        return page

    writer = PdfWriter()

    # Cover as page 1
    cover_reader = PdfReader(str(COVER_PDF))
    for page in cover_reader.pages:
        writer.add_page(normalize_page_to_a4(page))

    # Body pages
    body_reader = PdfReader(str(BODY_PDF))
    for page in body_reader.pages:
        writer.add_page(normalize_page_to_a4(page))

    # Metadata
    writer.add_metadata({
        '/Title': 'The Developer System: AI-Driven Full Stack Web Development Reference Guide',
        '/Author': 'Z.ai',
        '/Subject': 'Complete 46-chapter developer reference guide',
        '/Creator': 'Z.ai',
        '/Producer': 'Z.ai',
    })

    FINAL_PDF.parent.mkdir(parents=True, exist_ok=True)
    with open(FINAL_PDF, 'wb') as f:
        writer.write(f)

    size_mb = os.path.getsize(FINAL_PDF) / (1024 * 1024)
    total_pages = len(writer.pages)
    print(f"[merge] Final PDF: {FINAL_PDF}")
    print(f"[merge] Size: {size_mb:.2f} MB, Pages: {total_pages}")


# ─── Main entry point ─────────────────────────────────────────────────────
def main():
    print("=" * 70)
    print("THE DEVELOPER SYSTEM — Reference Guide Generator")
    print("=" * 70)

    # Step 1: Build body PDF (TOC + all chapters)
    build_body_pdf()

    # Step 2: Render cover PDF
    cover_ok = render_cover_pdf()

    # Step 3: Merge cover + body
    if cover_ok:
        merge_cover_and_body()
    else:
        print("[merge] Cover failed — using body PDF as final")
        import shutil
        shutil.copy(BODY_PDF, FINAL_PDF)

    print()
    print("=" * 70)
    print(f"✓ DELIVERABLE: {FINAL_PDF}")
    print("=" * 70)


if __name__ == '__main__':
    main()
