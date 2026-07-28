from __future__ import annotations

from pathlib import Path

from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    Image as RLImage,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from build_resumes import COPY


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output"
ASSET_DOCS = ROOT / "assets" / "docs"
PROFILE = ROOT / "assets" / "images" / "yuci-you.jpg"
THESIS_POSTER = ROOT / "assets" / "images" / "aes-gcm-thesis-poster.png"
ORCAD_HERO = ROOT / "assets" / "images" / "orcad-nvme-assembly.png"
ORCAD_STATUS = ROOT / "assets" / "images" / "orcad-drc-evidence.png"
CHINESE_FONT = Path(r"C:\Windows\Fonts\msjh.ttc")
CHINESE_BOLD_FONT = Path(r"C:\Windows\Fonts\msjhbd.ttc")

INK = colors.HexColor("#101313")
PAPER = colors.HexColor("#F2F3EE")
GREEN = colors.HexColor("#76B900")
GREEN_DARK = colors.HexColor("#4F7800")
CYAN = colors.HexColor("#148E9A")
AMBER = colors.HexColor("#A66A00")
GRAY = colors.HexColor("#5F6762")
LIGHT_GRAY = colors.HexColor("#D9DDD7")
WHITE = colors.white


def register_fonts() -> None:
    missing = [str(path) for path in (CHINESE_FONT, CHINESE_BOLD_FONT) if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Missing Chinese fonts: {missing}")
    pdfmetrics.registerFont(TTFont("MSJH", str(CHINESE_FONT), subfontIndex=0))
    pdfmetrics.registerFont(TTFont("MSJH-Bold", str(CHINESE_BOLD_FONT), subfontIndex=0))


def font_names(language: str) -> tuple[str, str]:
    return ("MSJH", "MSJH-Bold") if language == "zh" else ("Helvetica", "Helvetica-Bold")


def styles(language: str) -> dict[str, ParagraphStyle]:
    regular, bold = font_names(language)
    return {
        "body": ParagraphStyle(
            "body",
            fontName=regular,
            fontSize=8.2,
            leading=10.4,
            textColor=INK,
            spaceAfter=3,
        ),
        "small": ParagraphStyle(
            "small",
            fontName=regular,
            fontSize=7.1,
            leading=8.8,
            textColor=GRAY,
        ),
        "label": ParagraphStyle(
            "label",
            fontName=bold,
            fontSize=8.3,
            leading=10,
            textColor=GREEN_DARK,
            spaceBefore=4,
            spaceAfter=2,
        ),
        "name": ParagraphStyle(
            "name",
            fontName=bold,
            fontSize=25,
            leading=26,
            textColor=INK,
            spaceAfter=2,
        ),
        "target": ParagraphStyle(
            "target",
            fontName=bold,
            fontSize=8.2,
            leading=9.5,
            textColor=GREEN_DARK,
            spaceAfter=4,
        ),
        "project": ParagraphStyle(
            "project",
            fontName=bold,
            fontSize=8.7,
            leading=10.4,
            textColor=INK,
            spaceBefore=2,
            spaceAfter=1,
        ),
        "resume_bullet": ParagraphStyle(
            "resume_bullet",
            fontName=regular,
            fontSize=7.85,
            leading=9.45,
            leftIndent=12,
            firstLineIndent=-8,
            bulletIndent=0,
            textColor=INK,
            spaceAfter=1.8,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            fontName=regular,
            fontSize=7.35,
            leading=8.75,
            leftIndent=11,
            firstLineIndent=-7,
            bulletIndent=0,
            textColor=INK,
            spaceAfter=1.2,
        ),
        "page_title": ParagraphStyle(
            "page_title",
            fontName=bold,
            fontSize=20,
            leading=21.5,
            textColor=INK,
            spaceAfter=4,
        ),
        "page_intro": ParagraphStyle(
            "page_intro",
            fontName=regular,
            fontSize=8.4,
            leading=10.6,
            textColor=GRAY,
            spaceAfter=7,
        ),
        "center": ParagraphStyle(
            "center",
            fontName=regular,
            fontSize=7.2,
            leading=9,
            alignment=TA_CENTER,
            textColor=GRAY,
        ),
    }


def page_decor(canvas, doc) -> None:
    canvas.saveState()
    width, height = letter
    canvas.setStrokeColor(LIGHT_GRAY)
    canvas.setLineWidth(0.5)
    canvas.line(30, 24, width - 30, 24)
    canvas.setFont("Helvetica", 6.8)
    canvas.setFillColor(GRAY)
    canvas.drawString(30, 13, "YUCI YOU · HARDWARE SYSTEMS PORTFOLIO")
    canvas.drawRightString(width - 30, 13, f"PAGE {doc.page} / 4")
    canvas.restoreState()


def sized_image(path: Path, width: float, height: float | None = None) -> RLImage:
    if height is None:
        with Image.open(path) as source:
            ratio = source.height / source.width
        height = width * ratio
    return RLImage(str(path), width=width, height=height)


def section_label(text: str, style: ParagraphStyle, color: colors.Color = GREEN_DARK) -> list:
    custom = ParagraphStyle(
        f"{style.name}-{text}",
        parent=style,
        textColor=color,
    )
    return [Spacer(1, 2), Paragraph(text, custom)]


def metric_table(language: str, metrics: list[tuple[str, str, str]], accent: colors.Color) -> Table:
    regular, bold = font_names(language)
    cells = []
    for label, value, note in metrics:
        cells.append(
            [
                Paragraph(label, ParagraphStyle("m-label", fontName="Helvetica-Bold", fontSize=6.1, leading=7.2, alignment=TA_CENTER, textColor=GRAY)),
                Paragraph(value, ParagraphStyle("m-value", fontName=bold, fontSize=14.5, leading=16, alignment=TA_CENTER, textColor=accent)),
                Paragraph(note, ParagraphStyle("m-note", fontName=regular, fontSize=5.9, leading=7, alignment=TA_CENTER, textColor=GRAY)),
            ]
        )
    table = Table([cells], colWidths=[1.88 * inch] * 4, rowHeights=[0.76 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PAPER),
                ("BOX", (0, 0), (-1, -1), 0.55, LIGHT_GRAY),
                ("INNERGRID", (0, 0), (-1, -1), 0.45, LIGHT_GRAY),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return table


def boundary_box(language: str, label: str, text: str, accent: colors.Color, st: dict[str, ParagraphStyle]) -> Table:
    regular, bold = font_names(language)
    label_style = ParagraphStyle("boundary-label", fontName=bold, fontSize=6.7, leading=8, textColor=WHITE, alignment=TA_CENTER)
    body_style = ParagraphStyle("boundary-body", fontName=regular, fontSize=7.2, leading=8.8, textColor=INK)
    table = Table(
        [[Paragraph(label, label_style), Paragraph(text, body_style)]],
        colWidths=[1.3 * inch, 6.22 * inch],
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), accent),
                ("BACKGROUND", (1, 0), (1, 0), colors.HexColor("#F7F8F4")),
                ("BOX", (0, 0), (-1, -1), 0.7, accent),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def page_banner(page_number: str, accent: colors.Color) -> Table:
    label = Paragraph(
        f"{page_number}  /  YUCI YOU · HARDWARE SYSTEMS PORTFOLIO",
        ParagraphStyle("banner", fontName="Helvetica-Bold", fontSize=7.2, leading=8, textColor=WHITE),
    )
    table = Table([[label]], colWidths=[7.52 * inch], rowHeights=[0.29 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), INK),
                ("LINEBEFORE", (0, 0), (0, 0), 7, accent),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


def resume_page(copy, st: dict[str, ParagraphStyle]) -> list:
    regular, bold = font_names(copy.language)
    identity = [
        Paragraph("YUCI YOU <font color='#4F7800' size='13'>尤裕淇</font>", st["name"]),
        Paragraph(copy.target, st["target"]),
        Paragraph(
            f"{copy.location} · <link href='mailto:loamin0708@gmail.com'>loamin0708@gmail.com</link> · +886 903 088 961<br/>"
            "<link href='https://github.com/ErenYagar'>github.com/ErenYagar</link> · "
            "<link href='https://erenyagar.github.io/soc-hardware-portfolio/'>portfolio website</link>",
            st["small"],
        ),
    ]
    header = Table(
        [[identity, sized_image(PROFILE, 0.82 * inch, 1.23 * inch)]],
        colWidths=[6.58 * inch, 0.94 * inch],
    )
    header.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )

    story: list = [header, HRFlowable(width="100%", thickness=5, color=GREEN, spaceBefore=3, spaceAfter=4)]
    story += section_label(copy.section_profile, st["label"])
    story.append(Paragraph(copy.summary, st["body"]))
    story += section_label(copy.section_skills, st["label"])

    skill_rows = []
    for label, value in copy.skills:
        skill_rows.append(
            [
                Paragraph(label, ParagraphStyle("skill-label", fontName=bold, fontSize=7.45, leading=8.8, textColor=GREEN_DARK)),
                Paragraph(value, ParagraphStyle("skill-value", fontName=regular, fontSize=7.45, leading=8.8, textColor=INK)),
            ]
        )
    skills_table = Table(skill_rows, colWidths=[0.95 * inch, 6.57 * inch])
    skills_table.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    story.append(skills_table)

    experience_block = [Paragraph(copy.section_experience, st["label"]), Paragraph(copy.experience, st["body"])]
    education_block = [
        Paragraph(copy.section_education, st["label"]),
        Paragraph(copy.education_ms, st["body"]),
        Paragraph(copy.education_bs, st["body"]),
    ]
    timeline = Table([[experience_block, education_block]], colWidths=[3.72 * inch, 3.8 * inch])
    timeline.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    story.append(timeline)
    story += section_label(copy.section_projects, st["label"])

    for title, tools, bullets in copy.projects:
        parts: list = [Paragraph(f"{title} <font color='#5F6762' size='7'>| {tools}</font>", st["project"])]
        parts.extend(Paragraph(item, st["resume_bullet"], bulletText="+") for item in bullets)
        story.append(KeepTogether(parts))

    alignment_title = "ROLE ALIGNMENT" if copy.language == "en" else "職務對應"
    alignment_items = (
        [
            "SoC system software: hardware/software co-design, low-level MMIO control, early firmware, interrupts, fault recovery, and telemetry.",
            "Power and performance: clock-enable power states, active/idle counters, routed timing, host-observed benchmarks, and explicit measurement boundaries.",
            "Complex debugging: deterministic fault injection, watchdog timeout, stable crash capture, bounded recovery, regression automation, and evidence-first documentation.",
        ]
        if copy.language == "en"
        else [
            "SoC 系統軟體：軟硬體協同設計、low-level MMIO control、early firmware、interrupt、fault recovery 與 telemetry。",
            "功耗與效能：clock-enable power state、active／idle counter、routed timing、host-observed benchmark 與明確量測邊界。",
            "複雜除錯：deterministic fault injection、watchdog timeout、stable crash capture、bounded recovery、regression automation 與 evidence-first 文件。",
        ]
    )
    story += section_label(alignment_title, st["label"])
    story.extend(Paragraph(item, st["resume_bullet"], bulletText="+") for item in alignment_items)
    return story


def project_header(page_no: str, title: str, intro: str, accent: colors.Color, st: dict[str, ParagraphStyle]) -> list:
    title_style = ParagraphStyle("page-title-accent", parent=st["page_title"], textColor=accent)
    return [page_banner(page_no, accent), Spacer(1, 7), Paragraph(title, title_style), Paragraph(intro, st["page_intro"])]


def soc_page(copy, st: dict[str, ParagraphStyle]) -> list:
    regular, bold = font_names(copy.language)
    story = project_header("02", copy.soc_title, copy.soc_intro, GREEN_DARK, st)
    arch = Table(
        [[Paragraph(text, ParagraphStyle("arch", fontName=bold, fontSize=7, leading=8.2, alignment=TA_CENTER, textColor=INK)) for text in ("PYTHON CLI", "MICROBLAZE FW", "AXI4-LITE / BRAM", "CONTROL + AES-GCM")]],
        colWidths=[1.88 * inch] * 4,
    )
    arch.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EAF1DE")), ("BOX", (0, 0), (-1, -1), 0.7, GREEN_DARK), ("INNERGRID", (0, 0), (-1, -1), 0.45, GREEN_DARK), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
    story += [arch, Spacer(1, 6)]
    story.append(metric_table(copy.language, [("BOARD NIST", "15,750", "PASS · 0 FAIL"), ("AUTH RECOVERY", "3,919", "EXPECTED FAILURES"), ("ROUTED NETS", "46,822", "0 ROUTE ERRORS"), ("UART BENCH", "20.7", "JOBS/S HOST-OBSERVED")], GREEN_DARK))
    story += section_label(copy.soc_behavior_title, st["label"], GREEN_DARK)
    story.extend(Paragraph(item, st["bullet"], bulletText="+") for item in copy.soc_behaviors)

    recovery_rows = []
    for number, text in (("01", "ACCEPT VALID JOB / PRESERVE JOB ID"), ("02", "INJECT TIMEOUT / WATCHDOG FIRES"), ("03", "CAPTURE SNAPSHOT / BLOCK / SOFT RESET"), ("04", "PRESERVE DUMP / NEXT JOB COMPLETES")):
        recovery_rows.append([Paragraph(number, ParagraphStyle("step-no", fontName="Helvetica-Bold", fontSize=7.2, leading=8, alignment=TA_CENTER)), Paragraph(text, ParagraphStyle("step", fontName="Helvetica-Bold", fontSize=6.9, leading=8, textColor=INK))])
    recovery = Table(recovery_rows, colWidths=[0.55 * inch, 6.97 * inch])
    recovery.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, -1), GREEN), ("BACKGROUND", (1, 0), (1, -1), PAPER), ("BOX", (0, 0), (-1, -1), 0.45, LIGHT_GRAY), ("INNERGRID", (0, 0), (-1, -1), 0.35, LIGHT_GRAY), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    story += [Spacer(1, 4), recovery, Spacer(1, 5), Paragraph("<link href='https://github.com/ErenYagar/fault-tolerant-fpga-soc-accelerator'>github.com/ErenYagar/fault-tolerant-fpga-soc-accelerator</link>", st["small"]), boundary_box(copy.language, "EVIDENCE BOUNDARY", copy.soc_boundary, GREEN_DARK, st)]
    return story


def board_page(copy, st: dict[str, ParagraphStyle]) -> list:
    story = project_header("03", copy.board_title, copy.board_intro, AMBER, st)
    story += [sized_image(ORCAD_HERO, 7.52 * inch, 3.9 * inch), Spacer(1, 5)]
    story.append(metric_table(copy.language, [("STACKUP", "6", "LAYERS"), ("DIFF PAIRS", "9", "GROUPS"), ("NATIVE DRC", "0", "UP TO DATE"), ("UNCONNECTED", "0", "ACTIVE RATS 0")], AMBER))
    story += section_label(copy.board_deliverables_title, st["label"], AMBER)
    story.extend(Paragraph(item, st["bullet"], bulletText="+") for item in copy.board_deliverables)
    evidence = Table(
        [[sized_image(ORCAD_STATUS, 1.9 * inch, 1.07 * inch), [Paragraph("NATIVE TOOL STATUS", ParagraphStyle("native", fontName="Helvetica-Bold", fontSize=7, leading=8, textColor=AMBER)), Paragraph("DRC 0 · UNROUTED 0 · SHAPE ISLANDS 0", st["small"]), Paragraph("<link href='https://github.com/ErenYagar/nvidia-lde-orcad-portfolio'>github.com/ErenYagar/nvidia-lde-orcad-portfolio</link>", st["small"])]]],
        colWidths=[2.1 * inch, 5.42 * inch],
    )
    evidence.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.45, LIGHT_GRAY), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    story += [Spacer(1, 4), evidence, Spacer(1, 5), boundary_box(copy.language, "OPEN FABRICATION GATE", copy.board_boundary, AMBER, st)]
    return story


def thesis_page(copy, st: dict[str, ParagraphStyle]) -> list:
    story = project_header("04", copy.thesis_title, copy.thesis_intro, CYAN, st)
    story += [sized_image(THESIS_POSTER, 7.45 * inch, 4.97 * inch), Spacer(1, 5)]
    story.append(metric_table(copy.language, [("AES-GCM-256", "1.065", "GBPS @ 125 MHZ"), ("NIST", "59,161", "ALL PASSED"), ("UART BOARD", "180", "ALL EXPECTED"), ("COMMAND / ACK", "900/900", "0 LOST")], CYAN))
    story += section_label(copy.thesis_contribution_title, st["label"], CYAN)
    story.extend(Paragraph(item, st["bullet"], bulletText="+") for item in copy.thesis_contributions)
    story += [Paragraph("<link href='https://erenyagar.github.io/soc-hardware-portfolio/assets/docs/M1181422.pdf'>Full thesis: M1181422.pdf</link>", st["small"]), boundary_box(copy.language, "MEASUREMENT BOUNDARY", copy.thesis_boundary, CYAN, st)]
    return story


def build(language: str) -> Path:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    ASSET_DOCS.mkdir(parents=True, exist_ok=True)
    copy = COPY[language]
    st = styles(language)
    suffix = "EN" if language == "en" else "ZH"
    output = OUTPUT / f"Yuci_You_Hardware_Portfolio_{suffix}.pdf"
    doc = SimpleDocTemplate(
        str(output),
        pagesize=letter,
        leftMargin=0.49 * inch,
        rightMargin=0.49 * inch,
        topMargin=0.36 * inch,
        bottomMargin=0.38 * inch,
        title="Yuci You - SoC and Hardware Systems Portfolio",
        author="Yuci You",
        subject="NVIDIA New College Graduate application portfolio",
    )
    story = resume_page(copy, st)
    story += [PageBreak(), *soc_page(copy, st), PageBreak(), *board_page(copy, st), PageBreak(), *thesis_page(copy, st)]
    doc.build(story, onFirstPage=page_decor, onLaterPages=page_decor)
    return output


def extract_resume(portfolio: Path, suffix: str) -> Path:
    reader = PdfReader(str(portfolio))
    if len(reader.pages) != 4:
        raise ValueError(f"Expected 4 pages in {portfolio.name}, found {len(reader.pages)}")
    output = OUTPUT / f"Yuci_You_NVIDIA_SOC_Resume_{suffix}.pdf"
    writer = PdfWriter()
    writer.add_page(reader.pages[0])
    writer.add_metadata({"/Title": "Yuci You - NVIDIA SoC Resume", "/Author": "Yuci You"})
    with output.open("wb") as stream:
        writer.write(stream)
    return output


def main() -> int:
    register_fonts()
    for language in ("en", "zh"):
        suffix = "EN" if language == "en" else "ZH"
        portfolio = build(language)
        resume = extract_resume(portfolio, suffix)
        for artifact in (portfolio, resume):
            target = ASSET_DOCS / artifact.name
            target.write_bytes(artifact.read_bytes())
            print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
