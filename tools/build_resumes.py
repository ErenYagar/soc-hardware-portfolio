from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output"
PROFILE = ROOT / "assets" / "images" / "yuci-you.jpg"
SOC_POSTER = ROOT / "assets" / "images" / "aes-gcm-thesis-poster.png"
ORCAD_HERO = ROOT / "assets" / "images" / "orcad-nvme-assembly.png"
ORCAD_STATUS = ROOT / "assets" / "images" / "orcad-drc-evidence.png"

BLACK = "101313"
PAPER = "F2F3EE"
GREEN = "76B900"
GREEN_DARK = "4F7800"
CYAN = "148E9A"
GRAY = "5F6762"
LIGHT_GRAY = "D9DDD7"
AMBER = "A66A00"
WHITE = "FFFFFF"


@dataclass(frozen=True)
class Copy:
    language: str
    target: str
    summary: str
    location: str
    section_profile: str
    section_skills: str
    section_experience: str
    section_education: str
    section_projects: str
    experience: str
    education_ms: str
    education_bs: str
    skills: list[tuple[str, str]]
    projects: list[tuple[str, str, list[str]]]
    soc_title: str
    soc_intro: str
    soc_behavior_title: str
    soc_behaviors: list[str]
    soc_boundary: str
    board_title: str
    board_intro: str
    board_deliverables_title: str
    board_deliverables: list[str]
    board_boundary: str
    thesis_title: str
    thesis_intro: str
    thesis_contribution_title: str
    thesis_contributions: list[str]
    thesis_boundary: str


COPY = {
    "en": Copy(
        language="en",
        target="SOC SYSTEM SOFTWARE · EMBEDDED FIRMWARE · BOARD DESIGN",
        summary=(
            "M.S. electrical engineer working across RTL, bare-metal firmware, MMIO/IRQ control, "
            "FPGA board validation, and Cadence PCB design. Builds reproducible evidence for "
            "failures, timing, recovery, and hardware/software interfaces."
        ),
        location="Hsinchu, Taiwan",
        section_profile="PROFILE",
        section_skills="CORE SKILLS",
        section_experience="EXPERIENCE",
        section_education="EDUCATION",
        section_projects="SELECTED ENGINEERING EVIDENCE",
        experience="Teaching / Research Assistant, Feng Chia University · Sep 2022 – Jul 2026",
        education_ms="M.S. Electrical Engineering, Feng Chia University · 2026",
        education_bs="B.S. Electrical Engineering, Feng Chia University · 2022",
        skills=[
            ("SYSTEM SW", "C/C++, bare-metal MicroBlaze, MMIO, interrupts, bounded timeouts, queues, crash recovery"),
            ("RTL / FPGA", "SystemVerilog, Verilog, SVA, AXI4-Lite, BRAM, AES-GCM, ModelSim, XSIM, Vivado, Tcl"),
            ("BOARD / EDA", "OrCAD X Capture, Allegro, PSpice, 3DX, differential pairs, power planes, DRC, Gerber, IPC-2581"),
            ("HOST / TEST", "Python, UART, CRC32 protocol, self-checking tests, regression, fault injection, evidence automation"),
            ("PLATFORMS", "Arty A7-100T, Raspberry Pi 4, SPI, I2C, GPIO, Wi-Fi UDP, Linux development environment"),
        ],
        projects=[
            (
                "Fault-Tolerant FPGA SoC Accelerator",
                "SystemVerilog · C · Python · Vivado",
                [
                    "Built MicroBlaze/AXI4-Lite control, IRQ/RW1C handling, watchdog, crash snapshot, recovery, power states, counters, and UART CLI around a preserved AES-GCM datapath.",
                    "Executed 15,750/15,750 board NIST cases with 0 failures; recovered all 3,919 expected authentication failures. Final routed 50 MHz timing: WNS +0.030 ns, 0 route errors.",
                ],
            ),
            (
                "PCIe Gen3 x4 to M.2 NVMe Adapter",
                "OrCAD X · Allegro · PSpice · 3DX",
                [
                    "Completed six-layer RevK interview digital closure with 9 differential-pair groups, DRC=0, unconnected=0, active rats=0, power-plane review, AP242 STEP, and hash-bound manufacturing outputs.",
                    "Kept fabrication, PCIe compliance, impedance sign-off, and bench qualification explicitly unverified; preserved failed/runtime-limited PSpice recovery evidence.",
                ],
            ),
            (
                "AES-GCM-256 FPGA Secure Data Link",
                "M.S. Thesis · Verilog · Hardware Validation",
                [
                    "Designed AES-GCM-128/192/256 RTL integrating AES, GCTR, GHASH, tag generation/verification, and tamper rejection; passed 59,161 NIST cases and 180/180 UART board tests.",
                    "Reached 1.065 Gbps core-only AES-GCM-256 throughput at 125 MHz and integrated ML-KEM/HKDF key establishment with Raspberry Pi, SPI, Wi-Fi UDP, FPGA, and a PC ground station.",
                ],
            ),
        ],
        soc_title="FAULT-TOLERANT FPGA SOC ACCELERATOR",
        soc_intro=(
            "An interview-oriented SoC platform that turns a preserved AES-256-GCM core into an observable, "
            "recoverable accelerator stack spanning host protocol, bare-metal firmware, AXI/MMIO control, and RTL."
        ),
        soc_behavior_title="SYSTEM BEHAVIOR",
        soc_behaviors=[
            "AXI4-Lite slave accepts independent AW/W arrival, applies backpressure, holds stable responses, and reports invalid addresses.",
            "MicroBlaze firmware probes identity/version, submits fixed-size queued jobs, services AXI INTC interrupts, and never waits without a timeout.",
            "Injected timeout captures job ID/status/error/cycles, blocks admission, preserves the crash dump through soft reset, and permits the next valid job.",
            "ACTIVE/IDLE/QUIESCE/SLEEP use clock-enable activity management—not LUT-gated clocks or voltage scaling.",
        ],
        soc_boundary=(
            "Evidence: ModelSim RTL suites; Vivado 2021.1 routed implementation; physical Arty A7 UART/MMIO/IRQ/AES/recovery. "
            "Not claimed: Linux/GPU driver, DMA, DDR3, full DVFS, physical FPGA power, or pure IRQ latency."
        ),
        board_title="PCIE GEN3 X4 → M.2 NVME ADAPTER",
        board_intro=(
            "A six-layer RevK digital design exercise covering architecture, protected power delivery, differential-pair constraints, "
            "3D/mechanical review, manufacturing data, automated release checks, and honest validation gates."
        ),
        board_deliverables_title="DIGITAL CLOSURE & RELEASE",
        board_deliverables=[
            "12 V slot input → TPS259472 eFuse → TPS543620 6 A buck → Kelvin shunt → 3.3 V NVMe rail, with INA238 and TMP1075 telemetry.",
            "Native RevK audit: DRC 0, unconnected 0, active rats 0, PCIe unconnected 0, shape islands 0; nine differential-pair groups.",
            "Generated Gerber review files, NC Drill, IPC-2581-C, BOM, preliminary P&P, assembly artwork, AP242 STEP, CAM previews, and SHA-256 manifest.",
            "Python validators check CSV schemas, BOM fields, duplicate pins, net names, 3D mapping, SSD policy, and delivery manifests.",
        ],
        board_boundary=(
            "Interview_Digital_Complete, not Fabrication_Ready. Fabricator stack-up/impedance sign-off, controlled-spec review, exact mechanical models, "
            "fabrication, power-up, PCIe enumeration, SI/compliance, thermal, and stress testing remain open."
        ),
        thesis_title="M1181422 · AES-GCM-256 FPGA SECURE DATA LINK",
        thesis_intro=(
            "Design and Board-Level Validation of an AES-GCM-256 FPGA Encryption, Decryption, and Authentication System for IoT Packet Transmission."
        ),
        thesis_contribution_title="RESEARCH CONTRIBUTION",
        thesis_contributions=[
            "Verilog RTL integrates AES, GCTR, GHASH, and authentication-tag generation/verification for AES-GCM-128/192/256.",
            "All 59,161 NIST .rsp encrypt/decrypt/tag-mismatch cases passed; all 144 normal UART board cases passed and all 36 tampered cases were rejected.",
            "At 125 MHz and 64 KiB, AES-GCM-256 reached 1.065 Gbps core-only throughput using 4,506 LUT, 3,957 FF, 0 BRAM, and 0 DSP.",
            "ML-KEM-768 + HKDF-SHA256 established session keys across PC, Raspberry Pi, SPI, FPGA, and Wi-Fi UDP; 900/900 command/ACK pairs matched with zero loss.",
        ],
        thesis_boundary=(
            "Core throughput is not end-to-end throughput. Measured Arty 5 V input power excludes Pi/camera/Wi-Fi/PC; Vivado 0.303 W is an on-chip estimate. "
            "Software latency excludes display scan-out and is not optical glass-to-glass latency."
        ),
    ),
    "zh": Copy(
        language="zh",
        target="SOC 系統軟體 · 嵌入式韌體 · 板級設計",
        summary=(
            "電機工程碩士，橫跨 RTL、bare-metal 韌體、MMIO／IRQ 控制、FPGA 板級驗證與 Cadence PCB 設計。"
            "重視 failure、timing、recovery 與軟硬體介面的可重現證據。"
        ),
        location="新竹，台灣",
        section_profile="專業摘要",
        section_skills="核心技能",
        section_experience="經歷",
        section_education="學歷",
        section_projects="代表工程證據",
        experience="逢甲大學，研究／教學助理 · 2022 年 9 月 – 2026 年 7 月",
        education_ms="逢甲大學，電機工程學系碩士 · 2026",
        education_bs="逢甲大學，電機工程學系學士 · 2022",
        skills=[
            ("系統軟體", "C／C++、bare-metal MicroBlaze、MMIO、interrupt、bounded timeout、queue、crash recovery"),
            ("RTL／FPGA", "SystemVerilog、Verilog、SVA、AXI4-Lite、BRAM、AES-GCM、ModelSim、XSIM、Vivado、Tcl"),
            ("板級／EDA", "OrCAD X Capture、Allegro、PSpice、3DX、差分對、電源平面、DRC、Gerber、IPC-2581"),
            ("Host／測試", "Python、UART、CRC32 protocol、self-checking test、regression、fault injection、證據自動化"),
            ("平台", "Arty A7-100T、Raspberry Pi 4、SPI、I2C、GPIO、Wi-Fi UDP、Linux 開發環境"),
        ],
        projects=[
            (
                "Fault-Tolerant FPGA SoC Accelerator",
                "SystemVerilog · C · Python · Vivado",
                [
                    "以保留的 AES-GCM datapath 建立 MicroBlaze／AXI4-Lite 控制、IRQ／RW1C、watchdog、crash snapshot、recovery、power state、counter 與 UART CLI。",
                    "實體板執行 15,750／15,750 筆 NIST 案例且 0 failure；3,919 筆預期 authentication failure 全數恢復。50 MHz 路由後 WNS +0.030 ns、0 route error。",
                ],
            ),
            (
                "PCIe Gen3 x4 至 M.2 NVMe 轉接板",
                "OrCAD X · Allegro · PSpice · 3DX",
                [
                    "完成六層 RevK 面試數位 closure：9 組差分對、DRC=0、unconnected=0、active rats=0、power-plane review、AP242 STEP 與 hash-bound 製造輸出。",
                    "明確保留 fabrication、PCIe compliance、impedance sign-off 與 bench qualification 未驗證狀態；保留 PSpice recovery 失敗與 runtime-limit 證據。",
                ],
            ),
            (
                "AES-GCM-256 FPGA 安全資料鏈",
                "碩士論文 · Verilog · 板級驗證",
                [
                    "設計 AES-GCM-128／192／256 RTL，整合 AES、GCTR、GHASH、tag generation／verification 與 tamper rejection；完成 59,161 筆 NIST 與 180／180 筆 UART 板端測試。",
                    "AES-GCM-256 核心於 125 MHz 達 1.065 Gbps，並整合 ML-KEM／HKDF、Raspberry Pi、SPI、Wi-Fi UDP、FPGA 與 PC 地面站。",
                ],
            ),
        ],
        soc_title="FAULT-TOLERANT FPGA SOC ACCELERATOR",
        soc_intro=(
            "將保留的 AES-256-GCM core 建構成可觀測、可恢復的 accelerator stack，涵蓋 host protocol、bare-metal firmware、AXI／MMIO control 與 RTL。"
        ),
        soc_behavior_title="系統行為",
        soc_behaviors=[
            "AXI4-Lite slave 支援 AW／W 獨立抵達、backpressure、stable response 與 invalid-address response。",
            "MicroBlaze 韌體驗證 identity／version、固定大小 queue、AXI INTC ISR，且所有 hardware wait 都有 timeout。",
            "注入 timeout 後捕捉 job ID／status／error／cycles，封鎖新 job、保留 crash dump、soft reset，並允許下一筆正常工作成功。",
            "ACTIVE／IDLE／QUIESCE／SLEEP 使用 clock-enable activity management，不使用 LUT gated clock 或 voltage scaling。",
        ],
        soc_boundary=(
            "證據：ModelSim RTL、Vivado 2021.1 routed implementation、Arty A7 實體板 UART／MMIO／IRQ／AES／recovery。"
            "未宣稱 Linux／GPU driver、DMA、DDR3、完整 DVFS、實測 FPGA 功率或純 IRQ latency。"
        ),
        board_title="PCIE GEN3 X4 → M.2 NVME 轉接板",
        board_intro=(
            "六層 RevK 數位設計作品，涵蓋架構、受保護電源、差分對約束、3D／mechanical review、製造資料、自動化 release check 與誠實驗證 gate。"
        ),
        board_deliverables_title="數位 CLOSURE 與 RELEASE",
        board_deliverables=[
            "12 V slot → TPS259472 eFuse → TPS543620 6 A buck → Kelvin shunt → 3.3 V NVMe rail，並配置 INA238 與 TMP1075 telemetry。",
            "RevK native audit：DRC 0、unconnected 0、active rats 0、PCIe unconnected 0、shape islands 0；共 9 組 differential pairs。",
            "產生 Gerber review、NC Drill、IPC-2581-C、BOM、preliminary P&P、assembly artwork、AP242 STEP、CAM preview 與 SHA-256 manifest。",
            "Python validator 檢查 CSV schema、BOM fields、duplicate pin、net name、3D mapping、SSD policy 與 delivery manifest。",
        ],
        board_boundary=(
            "Interview_Digital_Complete，但不是 Fabrication_Ready。尚待板廠 stack-up／impedance sign-off、受控規格審查、exact mechanical model、"
            "製造、上電、PCIe enumeration、SI／compliance、thermal 與 stress test。"
        ),
        thesis_title="M1181422 · AES-GCM-256 FPGA 安全資料鏈",
        thesis_intro="應用於 IoT 封包傳輸之 AES-GCM-256 FPGA 加解密與認證系統設計及板級驗證。",
        thesis_contribution_title="研究貢獻",
        thesis_contributions=[
            "Verilog RTL 整合 AES、GCTR、GHASH 與 authentication-tag generation／verification，支援 AES-GCM-128／192／256。",
            "59,161 筆 NIST .rsp 加密／解密／tag mismatch 全通過；144 筆正常 UART 板級測試全通過，36 筆竄改案例全數拒絕。",
            "125 MHz、64 KiB 下，AES-GCM-256 core-only throughput 為 1.065 Gbps；4,506 LUT、3,957 FF、0 BRAM、0 DSP。",
            "以 ML-KEM-768 + HKDF-SHA256 建立 session key，整合 PC、Raspberry Pi、SPI、FPGA 與 Wi-Fi UDP；900／900 筆 command／ACK 配對成功且零遺失。",
        ],
        thesis_boundary=(
            "核心吞吐率不等於端到端 throughput。Arty 5 V 實測功率不含 Pi／camera／Wi-Fi／PC；Vivado 0.303 W 為晶片內估算。"
            "軟體 latency 不含 display scan-out，並非 optical glass-to-glass latency。"
        ),
    ),
}


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = tc_pr.find(qn("w:shd"))
    if shading is None:
        shading = OxmlElement("w:shd")
        tc_pr.append(shading)
    shading.set(qn("w:fill"), fill)


def set_cell_margins(cell, top: int = 80, start: int = 120, bottom: int = 80, end: int = 120) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for key, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{key}"))
        if node is None:
            node = OxmlElement(f"w:{key}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths_dxa: list[int], indent_dxa: int = 0) -> None:
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths_dxa)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent_dxa))
    tbl_ind.set(qn("w:type"), "dxa")

    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_dxa:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            width = widths_dxa[min(idx, len(widths_dxa) - 1)]
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)


def set_table_borders(table, color: str, size: int = 4) -> None:
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        element = borders.find(qn(f"w:{edge}"))
        if element is None:
            element = OxmlElement(f"w:{edge}")
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), str(size))
        element.set(qn("w:color"), color)


def remove_table_borders(table) -> None:
    set_table_borders(table, WHITE, 0)
    borders = table._tbl.tblPr.find(qn("w:tblBorders"))
    assert borders is not None
    for child in borders:
        child.set(qn("w:val"), "nil")


def set_font(run, language: str, size: float, bold: bool = False, color: str = BLACK, name: str | None = None) -> None:
    font_name = name or ("Microsoft JhengHei" if language == "zh" else "Aptos")
    run.font.name = font_name
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:ascii"), font_name)
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), font_name)
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), font_name)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)


def add_hyperlink(paragraph, text: str, url: str, language: str, size: float = 8.2, color: str = GREEN_DARK) -> None:
    relationship_id = paragraph.part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), relationship_id)
    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color_node = OxmlElement("w:color")
    color_node.set(qn("w:val"), color)
    r_pr.append(color_node)
    size_node = OxmlElement("w:sz")
    size_node.set(qn("w:val"), str(int(size * 2)))
    r_pr.append(size_node)
    fonts = OxmlElement("w:rFonts")
    font_name = "Microsoft JhengHei" if language == "zh" else "Aptos"
    fonts.set(qn("w:ascii"), font_name)
    fonts.set(qn("w:hAnsi"), font_name)
    fonts.set(qn("w:eastAsia"), font_name)
    r_pr.append(fonts)
    run.append(r_pr)
    text_node = OxmlElement("w:t")
    text_node.text = text
    run.append(text_node)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def set_picture_alt_text(inline_shape, title: str, description: str) -> None:
    doc_pr = inline_shape._inline.docPr
    doc_pr.set("title", title)
    doc_pr.set("descr", description)


def shade_paragraph(paragraph, fill: str) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    shading = p_pr.find(qn("w:shd"))
    if shading is None:
        shading = OxmlElement("w:shd")
        p_pr.append(shading)
    shading.set(qn("w:fill"), fill)


def add_page_number(paragraph) -> None:
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run("PAGE ")
    set_font(run, "en", 7.5, color=GRAY, name="Consolas")
    field_begin = OxmlElement("w:fldChar")
    field_begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = " PAGE "
    field_end = OxmlElement("w:fldChar")
    field_end.set(qn("w:fldCharType"), "end")
    run._r.append(field_begin)
    run._r.append(instruction)
    run._r.append(field_end)
    suffix = paragraph.add_run(" / 4")
    set_font(suffix, "en", 7.5, color=GRAY, name="Consolas")


def configure_document(doc: Document, language: str) -> None:
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.38)
    section.bottom_margin = Inches(0.42)
    section.left_margin = Inches(0.46)
    section.right_margin = Inches(0.46)
    section.header_distance = Inches(0.18)
    section.footer_distance = Inches(0.2)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Microsoft JhengHei" if language == "zh" else "Aptos"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft JhengHei" if language == "zh" else "Aptos")
    normal.font.size = Pt(8.8)
    normal.font.color.rgb = RGBColor.from_string(BLACK)
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.line_spacing = 1.05

    for style_name, size, before, after, color in (
        ("Heading 1", 17, 4, 5, BLACK),
        ("Heading 2", 11, 5, 2.5, GREEN_DARK),
        ("Heading 3", 9.5, 3, 2, BLACK),
    ):
        style = styles[style_name]
        style.font.name = "Microsoft JhengHei" if language == "zh" else "Aptos Display"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft JhengHei" if language == "zh" else "Aptos Display")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    bullet = styles["List Bullet"]
    bullet.font.name = "Microsoft JhengHei" if language == "zh" else "Aptos"
    bullet._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft JhengHei" if language == "zh" else "Aptos")
    bullet.font.size = Pt(8.4)
    bullet.paragraph_format.left_indent = Inches(0.2)
    bullet.paragraph_format.first_line_indent = Inches(-0.12)
    bullet.paragraph_format.space_after = Pt(2.5)
    bullet.paragraph_format.line_spacing = 1.02

    footer = section.footer.paragraphs[0]
    add_page_number(footer)


def add_section_label(doc: Document, text: str, language: str, color: str = GREEN_DARK) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(4)
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.paragraph_format.keep_with_next = True
    run = paragraph.add_run(text.upper() if language == "en" else text)
    set_font(run, language, 9.2, bold=True, color=color)


def add_label_value(doc: Document, label: str, value: str, language: str) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(1.4)
    label_run = paragraph.add_run(f"{label}  ")
    set_font(label_run, language, 7.8, bold=True, color=GREEN_DARK)
    value_run = paragraph.add_run(value)
    set_font(value_run, language, 8.2, color=BLACK)


def add_bullet(doc: Document, text: str, language: str, size: float = 8.4) -> None:
    paragraph = doc.add_paragraph(style="List Bullet")
    run = paragraph.add_run(text)
    set_font(run, language, size, color=BLACK)


def add_identity_header(doc: Document, copy: Copy) -> None:
    table = doc.add_table(rows=1, cols=2)
    set_table_geometry(table, [7440, 960])
    remove_table_borders(table)
    left, right = table.rows[0].cells
    left.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    right.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_margins(left, 0, 0, 0, 160)
    set_cell_margins(right, 0, 0, 0, 0)

    name_p = left.paragraphs[0]
    name_p.paragraph_format.space_after = Pt(0)
    name = name_p.add_run("YUCI YOU")
    set_font(name, copy.language, 27, bold=True, color=BLACK, name="Aptos Display")
    chinese = name_p.add_run("  尤裕淇")
    set_font(chinese, "zh", 14, bold=True, color=GREEN_DARK)

    target_p = left.add_paragraph()
    target_p.paragraph_format.space_after = Pt(3)
    target = target_p.add_run(copy.target)
    set_font(target, copy.language, 8.4, bold=True, color=GREEN_DARK, name="Consolas" if copy.language == "en" else None)

    contact = left.add_paragraph()
    contact.paragraph_format.space_after = Pt(0)
    contact.add_run(f"{copy.location}  ·  ")
    add_hyperlink(contact, "loamin0708@gmail.com", "mailto:loamin0708@gmail.com", copy.language, 8.2, BLACK)
    contact.add_run("  ·  +886 903 088 961  ·  ")
    add_hyperlink(contact, "github.com/ErenYagar", "https://github.com/ErenYagar", copy.language, 8.2, BLACK)
    contact.add_run("  ·  ")
    add_hyperlink(
        contact,
        "portfolio",
        "https://erenyagar.github.io/soc-hardware-portfolio/",
        copy.language,
        8.2,
        GREEN_DARK,
    )
    for run in contact.runs:
        set_font(run, copy.language, 8.2, color=BLACK)

    photo_p = right.paragraphs[0]
    photo_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    inline = photo_p.add_run().add_picture(str(PROFILE), width=Inches(0.76), height=Inches(1.14))
    set_picture_alt_text(inline, "Yuci You", "Formal portrait of Yuci You in a dark suit")

    stripe = doc.add_paragraph()
    stripe.paragraph_format.space_before = Pt(3)
    stripe.paragraph_format.space_after = Pt(3)
    stripe.paragraph_format.line_spacing = 0.3
    shade_paragraph(stripe, GREEN)
    stripe.add_run(" ")


def add_resume_page(doc: Document, copy: Copy) -> None:
    add_identity_header(doc, copy)
    add_section_label(doc, copy.section_profile, copy.language)
    profile = doc.add_paragraph(copy.summary)
    profile.paragraph_format.space_after = Pt(2)

    add_section_label(doc, copy.section_skills, copy.language)
    for label, value in copy.skills:
        add_label_value(doc, label, value, copy.language)

    timeline = doc.add_table(rows=1, cols=2)
    set_table_geometry(timeline, [4200, 4200])
    remove_table_borders(timeline)
    for cell in timeline.rows[0].cells:
        set_cell_margins(cell, 20, 0, 20, 120)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
    left, right = timeline.rows[0].cells
    h = left.paragraphs[0]
    h_run = h.add_run(copy.section_experience)
    set_font(h_run, copy.language, 9.2, bold=True, color=GREEN_DARK)
    p = left.add_paragraph(copy.experience)
    p.paragraph_format.space_after = Pt(0)
    h = right.paragraphs[0]
    h_run = h.add_run(copy.section_education)
    set_font(h_run, copy.language, 9.2, bold=True, color=GREEN_DARK)
    p = right.add_paragraph(copy.education_ms)
    p.paragraph_format.space_after = Pt(0)
    p = right.add_paragraph(copy.education_bs)
    p.paragraph_format.space_after = Pt(0)

    add_section_label(doc, copy.section_projects, copy.language)
    for title, tools, bullets in copy.projects:
        heading = doc.add_paragraph()
        heading.paragraph_format.space_before = Pt(2.2)
        heading.paragraph_format.space_after = Pt(0.8)
        heading.paragraph_format.keep_with_next = True
        title_run = heading.add_run(title)
        set_font(title_run, copy.language, 9, bold=True, color=BLACK)
        tools_run = heading.add_run(f"  |  {tools}")
        set_font(tools_run, copy.language, 7.6, bold=False, color=GRAY)
        for bullet in bullets:
            add_bullet(doc, bullet, copy.language, 7.65)


def add_project_title(doc: Document, page_no: str, title: str, intro: str, copy: Copy, accent: str) -> None:
    banner = doc.add_paragraph()
    banner.paragraph_format.space_after = Pt(8)
    shade_paragraph(banner, BLACK)
    run = banner.add_run(f"  {page_no}  /  YUCI YOU · HARDWARE SYSTEMS PORTFOLIO")
    set_font(run, "en", 8.2, bold=True, color=WHITE, name="Consolas")

    title_p = doc.add_paragraph(style="Heading 1")
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(4)
    title_run = title_p.add_run(title)
    set_font(title_run, copy.language, 18.5, bold=True, color=accent, name="Aptos Display" if copy.language == "en" else None)

    intro_p = doc.add_paragraph(intro)
    intro_p.paragraph_format.space_after = Pt(7)
    intro_p.paragraph_format.line_spacing = 1.08


def add_metrics(doc: Document, copy: Copy, metrics: list[tuple[str, str, str]], accent: str) -> None:
    table = doc.add_table(rows=1, cols=4)
    set_table_geometry(table, [2100, 2100, 2100, 2100])
    set_table_borders(table, LIGHT_GRAY, 5)
    for cell, (label, value, note) in zip(table.rows[0].cells, metrics, strict=True):
        set_cell_shading(cell, PAPER)
        set_cell_margins(cell, 100, 100, 100, 100)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(label)
        set_font(r, "en", 6.7, bold=True, color=GRAY, name="Consolas")
        p = cell.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(value)
        set_font(r, "en", 15.5, bold=True, color=accent, name="Aptos Display")
        p = cell.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(note)
        set_font(r, copy.language, 6.5, color=GRAY, name="Consolas" if copy.language == "en" else None)


def add_boundary(doc: Document, text: str, copy: Copy, accent: str, label: str = "EVIDENCE BOUNDARY") -> None:
    table = doc.add_table(rows=1, cols=2)
    set_table_geometry(table, [1700, 6700])
    set_table_borders(table, accent, 6)
    label_cell, text_cell = table.rows[0].cells
    set_cell_shading(label_cell, accent)
    set_cell_shading(text_cell, "F6F7F3")
    for cell in table.rows[0].cells:
        set_cell_margins(cell, 100, 120, 100, 120)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p = label_cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(label)
    set_font(r, "en", 7.1, bold=True, color=WHITE if accent != GREEN else BLACK, name="Consolas")
    p = text_cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text)
    set_font(r, copy.language, 7.8, color=BLACK)


def add_soc_page(doc: Document, copy: Copy) -> None:
    doc.add_page_break()
    add_project_title(doc, "02", copy.soc_title, copy.soc_intro, copy, GREEN_DARK)
    architecture = doc.add_paragraph()
    architecture.alignment = WD_ALIGN_PARAGRAPH.CENTER
    architecture.paragraph_format.space_before = Pt(3)
    architecture.paragraph_format.space_after = Pt(8)
    r = architecture.add_run("PYTHON CLI  →  UART / CRC32  →  MICROBlaze  →  AXI4-LITE + BRAM  →  CONTROL / WATCHDOG / IRQ  →  AES-GCM")
    set_font(r, "en", 7.5, bold=True, color=GREEN_DARK, name="Consolas")

    add_metrics(
        doc,
        copy,
        [
            ("BOARD NIST", "15,750", "PASS · 0 FAIL"),
            ("AUTH RECOVERY", "3,919", "EXPECTED FAILURES"),
            ("ROUTED NETS", "46,822", "0 ROUTE ERRORS"),
            ("UART BENCH", "20.7", "JOBS/S HOST-OBSERVED"),
        ],
        GREEN_DARK,
    )
    add_section_label(doc, copy.soc_behavior_title, copy.language, GREEN_DARK)
    for item in copy.soc_behaviors:
        add_bullet(doc, item, copy.language, 8.35)

    flow = doc.add_table(rows=4, cols=2)
    set_table_geometry(flow, [900, 7500])
    set_table_borders(flow, LIGHT_GRAY, 4)
    steps = [
        ("01", "ACCEPT VALID JOB / PRESERVE JOB ID"),
        ("02", "INJECT TIMEOUT / WATCHDOG FIRES"),
        ("03", "CAPTURE SNAPSHOT / BLOCK NEW WORK / SOFT RESET"),
        ("04", "PRESERVE CRASH DUMP / NEXT VALID JOB COMPLETES"),
    ]
    for row, (number, text) in zip(flow.rows, steps, strict=True):
        set_cell_shading(row.cells[0], GREEN)
        set_cell_shading(row.cells[1], PAPER)
        for cell in row.cells:
            set_cell_margins(cell, 70, 100, 70, 100)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = row.cells[0].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(number)
        set_font(r, "en", 8.5, bold=True, color=BLACK, name="Consolas")
        p = row.cells[1].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        set_font(r, "en", 7.6, bold=True, color=BLACK, name="Consolas")

    add_section_label(doc, "KEY REPOSITORY", copy.language, GREEN_DARK)
    link_p = doc.add_paragraph()
    link_p.paragraph_format.space_after = Pt(5)
    add_hyperlink(
        link_p,
        "github.com/ErenYagar/fault-tolerant-fpga-soc-accelerator",
        "https://github.com/ErenYagar/fault-tolerant-fpga-soc-accelerator",
        copy.language,
        8.3,
        GREEN_DARK,
    )
    add_boundary(doc, copy.soc_boundary, copy, GREEN_DARK)


def add_board_page(doc: Document, copy: Copy) -> None:
    doc.add_page_break()
    add_project_title(doc, "03", copy.board_title, copy.board_intro, copy, AMBER)
    image_p = doc.add_paragraph()
    image_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_p.paragraph_format.space_after = Pt(5)
    inline = image_p.add_run().add_picture(str(ORCAD_HERO), width=Inches(6.55), height=Inches(3.56))
    set_picture_alt_text(inline, "RevK NVMe adapter", "3DX assembly view of the six-layer PCIe to M.2 NVMe adapter")

    add_metrics(
        doc,
        copy,
        [
            ("STACKUP", "6", "LAYERS"),
            ("DIFF PAIRS", "9", "GROUPS"),
            ("NATIVE DRC", "0", "UP TO DATE"),
            ("UNCONNECTED", "0", "ACTIVE RATS 0"),
        ],
        AMBER,
    )
    add_section_label(doc, copy.board_deliverables_title, copy.language, AMBER)
    for item in copy.board_deliverables:
        add_bullet(doc, item, copy.language, 7.75)

    evidence = doc.add_table(rows=1, cols=2)
    set_table_geometry(evidence, [2800, 5600])
    set_table_borders(evidence, LIGHT_GRAY, 4)
    image_cell, text_cell = evidence.rows[0].cells
    set_cell_margins(image_cell, 60, 60, 60, 60)
    set_cell_margins(text_cell, 90, 130, 90, 130)
    p = image_cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    inline = p.add_run().add_picture(str(ORCAD_STATUS), width=Inches(1.92), height=Inches(1.08))
    set_picture_alt_text(inline, "OrCAD DRC evidence", "Allegro 3DX status showing zero DRC errors and zero unrouted connections")
    p = text_cell.paragraphs[0]
    r = p.add_run("REPOSITORY\n")
    set_font(r, "en", 7.2, bold=True, color=AMBER, name="Consolas")
    add_hyperlink(
        p,
        "github.com/ErenYagar/nvidia-lde-orcad-portfolio",
        "https://github.com/ErenYagar/nvidia-lde-orcad-portfolio",
        copy.language,
        8.1,
        AMBER,
    )
    p = text_cell.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("INTERVIEW_DIGITAL_COMPLETE · NOT_FOR_FAB")
    set_font(r, "en", 7.1, bold=True, color=GRAY, name="Consolas")

    add_boundary(doc, copy.board_boundary, copy, AMBER, "OPEN FABRICATION GATE")


def add_thesis_page(doc: Document, copy: Copy) -> None:
    doc.add_page_break()
    add_project_title(doc, "04", copy.thesis_title, copy.thesis_intro, copy, CYAN)
    image_p = doc.add_paragraph()
    image_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_p.paragraph_format.space_after = Pt(5)
    inline = image_p.add_run().add_picture(str(SOC_POSTER), width=Inches(6.5), height=Inches(4.33))
    set_picture_alt_text(inline, "AES-GCM thesis poster", "Bilingual poster summarizing the AES-GCM FPGA secure data-link thesis")

    add_metrics(
        doc,
        copy,
        [
            ("AES-GCM-256", "1.065", "GBPS @ 125 MHZ"),
            ("NIST", "59,161", "ALL PASSED"),
            ("UART BOARD", "180", "ALL EXPECTED"),
            ("COMMAND / ACK", "900/900", "0 LOST"),
        ],
        CYAN,
    )
    add_section_label(doc, copy.thesis_contribution_title, copy.language, CYAN)
    for item in copy.thesis_contributions:
        add_bullet(doc, item, copy.language, 7.65)

    links = doc.add_paragraph()
    links.paragraph_format.space_after = Pt(4)
    r = links.add_run("THESIS  ")
    set_font(r, "en", 7.2, bold=True, color=CYAN, name="Consolas")
    add_hyperlink(
        links,
        "M1181422.pdf",
        "https://erenyagar.github.io/soc-hardware-portfolio/assets/docs/M1181422.pdf",
        copy.language,
        8.2,
        CYAN,
    )
    add_boundary(doc, copy.thesis_boundary, copy, CYAN, "MEASUREMENT BOUNDARY")


def build(language: str) -> Path:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    copy = COPY[language]
    doc = Document()
    configure_document(doc, language)
    add_resume_page(doc, copy)
    add_soc_page(doc, copy)
    add_board_page(doc, copy)
    add_thesis_page(doc, copy)
    suffix = "EN" if language == "en" else "ZH"
    output = OUTPUT / f"Yuci_You_Hardware_Portfolio_{suffix}.docx"
    doc.save(output)
    return output


def main() -> int:
    missing = [str(path) for path in (PROFILE, SOC_POSTER, ORCAD_HERO, ORCAD_STATUS) if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Missing source assets: {missing}")
    for language in ("en", "zh"):
        print(build(language))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
