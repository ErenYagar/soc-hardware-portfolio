const copy = {
  zh: {
    skip: "跳到主要內容",
    navCapabilities: "能力",
    navProjects: "專案",
    navReports: "報告",
    navContact: "聯絡",
    heroEyebrow: "SOC SYSTEM SOFTWARE · FPGA RTL · BOARD DESIGN",
    heroLine1: "從 RTL 到 Recovery，",
    heroLine2: "把硬體做成可除錯的系統。",
    heroLead: "電機工程碩士，橫跨 SystemVerilog RTL、bare-metal firmware、MMIO／IRQ、fault recovery、Python host automation 與 Cadence PCB。重點不只是功能完成，而是讓每個工程主張都能回到測試與證據。",
    viewProjects: "查看三個核心專案",
    downloadResume: "下載英文履歷",
    educationLabel: "學歷",
    educationValue: "逢甲大學 電機工程碩士 · 2026",
    locationLabel: "地點",
    locationValue: "新竹，台灣",
    serviceLabel: "兵役",
    serviceValue: "替代役已完成 · 2025/05–09",
    availability: "New College Graduate · Open to SoC / FPGA roles",
    metricSoc: "SoC 實體板 NIST cases",
    metricTiming: "50 MHz routed timing",
    metricBoard: "OrCAD RevK current rules",
    metricThesis: "論文 NIST cases",
    capabilitiesTitle: "跨越軟硬體邊界的工程能力",
    capabilitiesLead: "我把介面定義、RTL 行為、韌體狀態、host protocol 與驗證證據視為同一套系統，而不是彼此分離的檔案。",
    skillSystemTitle: "SoC System Software",
    skillSystemBody: "C/C++、bare-metal MicroBlaze、MMIO、interrupt／RW1C、bounded timeout、fixed queue、crash recovery。",
    skillRtlTitle: "RTL / FPGA Integration",
    skillRtlBody: "SystemVerilog／Verilog、SVA、AXI4-Lite、BRAM、AES-GCM adapter、clock/reset、Vivado Tcl 與 implementation closure。",
    skillVerifyTitle: "Verification & Debug",
    skillVerifyBody: "Self-checking tests、deterministic fault injection、watchdog、persistent snapshot、regression 與 claim-evidence traceability。",
    skillBoardTitle: "Board / EDA",
    skillBoardBody: "OrCAD X Capture、PSpice、Allegro PCB、3DX、differential pair、power plane、DRC 與 review-only manufacturing outputs。",
    skillHostTitle: "Host Automation",
    skillHostBody: "Python、UART、CRC32 protocol、CLI、benchmark、資料解析、generator unit tests 與 reproducible reports。",
    skillMethodTitle: "Evidence-First Engineering",
    skillMethodBody: "明確分開 simulated、implemented、board-measured、estimated 與 not verified；失敗結果保留，不包裝成 PASS。",
    projectsTitle: "三個專案，一條完整工程鏈",
    projectsLead: "從 accelerator control、板級設計到密碼學 RTL；每個專案都提供 GitHub、量化結果與未完成邊界。",
    socStatus: "實體板驗證 · 最新證據分支",
    socTitle: "讓 accelerator 在故障後仍能恢復運作",
    socSummary: "以 Arty A7-100T、MicroBlaze、AXI4-Lite 與保留的 AES-GCM datapath 建立完整 hardware／firmware／host stack，處理 command submission、interrupt、timeout、crash snapshot、automatic recovery 與 telemetry。",
    socMetric1: "板級 NIST cases",
    socMetric2: "128-byte job",
    socMetric3: "IRQ assertion → RW1C ack",
    socMetric4: "bounded payload throughput",
    reportZh: "中文專案說明",
    reportEn: "English Report",
    boundaryLabel: "證據邊界：",
    socBoundary: "0.496 W 是 routed vectorless estimate，不是實體 board power；沒有 Linux/GPU driver、DMA、DDR3 queue 或 full DVFS。",
    boardStatus: "Interview digital · Not for fabrication",
    boardTitle: "完成數位 closure，也保留失敗證據",
    boardSummary: "使用 OrCAD X Capture、PSpice、Allegro PCB 與 3DX，設計六層 PCIe-to-M.2 passive interposer；涵蓋受保護 12 V／3.3 V power tree、telemetry、routing、native design checks 與 mechanical review。",
    boardMetric1: "RevK digital design",
    boardMetric2: "native differential objects",
    boardMetric3: "DRC / unconnected / rats / islands",
    boardMetric4: "repository unit tests",
    designReviewZh: "中文 Design Review",
    designReviewEn: "English Design Review",
    boardBoundary: "PSpice recovery 3.109 V 為 FAIL；尚未 fabrication、PCIe compliance、SI/PI、thermal、enumeration 或 bench qualification。",
    thesisStatus: "M.S. thesis · RTL + board validation",
    thesisTitle: "從密碼核心到 IoT 封包傳輸",
    thesisSummary: "設計 AES-GCM-128／192／256 RTL，整合 AES、GCTR、GHASH、tag generation／verification 與 tamper rejection；再延伸至 ML-KEM／HKDF、Raspberry Pi、SPI、Wi-Fi UDP 與 PC ground station。",
    thesisMetric1: "NIST cases",
    thesisMetric2: "core-only · 125 MHz · 64 KiB",
    thesisMetric3: "UART board cases",
    thesisMetric4: "3,957 FF · 0 BRAM · 0 DSP",
    openThesis: "開啟碩士論文",
    openPortfolio: "完整英文作品集",
    thesisBoundary: "1.065 Gbit/s 是 AES-GCM-256 core-only throughput，不是 PC／Wi-Fi／Raspberry Pi／SPI end-to-end link rate。",
    reportsTitle: "剛完成的專案說明與證據入口",
    reportsLead: "兩頁摘要適合面試快速閱讀；Markdown、LaTeX 原始檔與完整工程報告保留可追溯細節。",
    reportZhTitle: "SoC 設計與驗證摘要",
    reportZhDesc: "繁體中文 · A4 兩頁 · 最新 evidence baseline",
    latexSourceTitle: "可重現 LaTeX 原始檔",
    latexSourceDesc: "共用 style、Fontconfig 與雙語 source",
    fullReportTitle: "NV_SOC 完整工程報告",
    fullReportDesc: "14 頁 technical report 與 evidence matrix",
    resumeTitle: "NVIDIA SoC 英文履歷",
    resumeDesc: "一頁 ATS resume · engineering evidence",
    workflowTitle: "我如何把複雜系統做成可驗證證據",
    workflow1Title: "Define the contract",
    workflow1Body: "先固定 register map、handshake、length unit、error semantics 與 reset default。",
    workflow2Title: "Break it deterministically",
    workflow2Body: "用 fault injection、timeout、backpressure 與 negative vectors 讓失敗可以重現。",
    workflow3Title: "Recover statefully",
    workflow3Body: "先保存 crash context，再 block、reset、reinitialize，最後證明下一筆 job 成功。",
    workflow4Title: "Report the boundary",
    workflow4Body: "把 simulation、implementation、board measurement、estimate 與 unknown 分開。",
    contactTitle: "需要能跨 RTL、firmware 與 board debug 的工程師？",
    contactLead: "我正在尋找 SoC system software、FPGA RTL／verification 或 board design 相關的新鮮人職缺。",
    footerEvidence: "Evidence baseline",
    footerNote: "所有量測主張保留其工程邊界。",
    backTop: "回到頂端 ↑"
  },
  en: {
    skip: "Skip to main content",
    navCapabilities: "Capabilities",
    navProjects: "Projects",
    navReports: "Reports",
    navContact: "Contact",
    heroEyebrow: "SOC SYSTEM SOFTWARE · FPGA RTL · BOARD DESIGN",
    heroLine1: "From RTL to recovery,",
    heroLine2: "I build hardware that can explain its failures.",
    heroLead: "M.S. electrical engineer working across SystemVerilog RTL, bare-metal firmware, MMIO/IRQ control, fault recovery, Python host automation, and Cadence PCB design. I focus on making every engineering claim traceable to a test and a source.",
    viewProjects: "View three core projects",
    downloadResume: "Download English resume",
    educationLabel: "Education",
    educationValue: "M.S. Electrical Engineering · FCU · 2026",
    locationLabel: "Location",
    locationValue: "Hsinchu, Taiwan",
    serviceLabel: "Service",
    serviceValue: "Alternative service completed · May–Sep 2025",
    availability: "New College Graduate · Open to SoC / FPGA roles",
    metricSoc: "SoC physical-board NIST cases",
    metricTiming: "50 MHz routed timing",
    metricBoard: "OrCAD RevK current rules",
    metricThesis: "Thesis NIST cases",
    capabilitiesTitle: "Engineering across the hardware/software boundary",
    capabilitiesLead: "I treat interface contracts, RTL behavior, firmware state, host protocols, and verification evidence as one system—not separate deliverables.",
    skillSystemTitle: "SoC System Software",
    skillSystemBody: "C/C++, bare-metal MicroBlaze, MMIO, interrupt/RW1C handling, bounded timeouts, fixed queues, and crash recovery.",
    skillRtlTitle: "RTL / FPGA Integration",
    skillRtlBody: "SystemVerilog/Verilog, SVA, AXI4-Lite, BRAM, AES-GCM adapters, clock/reset design, Vivado Tcl, and implementation closure.",
    skillVerifyTitle: "Verification & Debug",
    skillVerifyBody: "Self-checking tests, deterministic fault injection, watchdogs, persistent snapshots, regression, and claim-evidence traceability.",
    skillBoardTitle: "Board / EDA",
    skillBoardBody: "OrCAD X Capture, PSpice, Allegro PCB, 3DX, differential pairs, power planes, DRC, and review-only manufacturing outputs.",
    skillHostTitle: "Host Automation",
    skillHostBody: "Python, UART, CRC32 protocols, CLIs, benchmarks, data parsing, generator unit tests, and reproducible reporting.",
    skillMethodTitle: "Evidence-First Engineering",
    skillMethodBody: "Simulation, implementation, board measurement, estimates, and unknowns remain separate. Failed tests are retained—not relabeled as PASS.",
    projectsTitle: "Three projects. One end-to-end engineering chain.",
    projectsLead: "From accelerator control and board design to cryptographic RTL, each case includes its GitHub repository, quantitative evidence, and open boundaries.",
    socStatus: "Physical-board validation · latest evidence branch",
    socTitle: "An accelerator that can recover after a fault",
    socSummary: "A complete hardware/firmware/host stack around Arty A7-100T, MicroBlaze, AXI4-Lite, and a preserved AES-GCM datapath—covering command submission, interrupts, timeouts, crash snapshots, automatic recovery, and telemetry.",
    socMetric1: "physical-board NIST cases",
    socMetric2: "128-byte job",
    socMetric3: "IRQ assertion → RW1C ack",
    socMetric4: "bounded payload throughput",
    reportZh: "Chinese project brief",
    reportEn: "English project brief",
    boundaryLabel: "Evidence boundary: ",
    socBoundary: "0.496 W is a routed vectorless estimate, not physical board power. The project does not claim a Linux/GPU driver, DMA, DDR3 queue, or full DVFS.",
    boardStatus: "Interview digital · Not for fabrication",
    boardTitle: "Digital closure without hiding failed evidence",
    boardSummary: "A six-layer PCIe-to-M.2 passive interposer designed with OrCAD X Capture, PSpice, Allegro PCB, and 3DX, including protected 12 V/3.3 V power, telemetry, routing, native design checks, and mechanical review.",
    boardMetric1: "RevK digital design",
    boardMetric2: "native differential objects",
    boardMetric3: "DRC / unconnected / rats / islands",
    boardMetric4: "repository unit tests",
    designReviewZh: "Chinese design review",
    designReviewEn: "English design review",
    boardBoundary: "The 3.109 V PSpice recovery case failed. Fabrication, PCIe compliance, SI/PI, thermal, enumeration, and bench qualification are not claimed.",
    thesisStatus: "M.S. thesis · RTL + board validation",
    thesisTitle: "From cryptographic core to secure IoT packets",
    thesisSummary: "AES-GCM-128/192/256 RTL integrating AES, GCTR, GHASH, tag generation/verification, and tamper rejection, extended through ML-KEM/HKDF, Raspberry Pi, SPI, Wi-Fi UDP, FPGA, and a PC ground station.",
    thesisMetric1: "NIST cases",
    thesisMetric2: "core-only · 125 MHz · 64 KiB",
    thesisMetric3: "UART board cases",
    thesisMetric4: "3,957 FF · 0 BRAM · 0 DSP",
    openThesis: "Open M.S. thesis",
    openPortfolio: "Full English portfolio",
    thesisBoundary: "1.065 Gbit/s is AES-GCM-256 core-only throughput—not the end-to-end PC/Wi-Fi/Raspberry Pi/SPI link rate.",
    reportsTitle: "New project briefs and evidence entry points",
    reportsLead: "The two-page summaries are optimized for interviews; Markdown, LaTeX sources, and the full engineering report retain traceable detail.",
    reportZhTitle: "SoC Design & Verification Summary",
    reportZhDesc: "Traditional Chinese · A4 · 2 pages · latest evidence baseline",
    latexSourceTitle: "Reproducible LaTeX sources",
    latexSourceDesc: "Shared visual style, Fontconfig, and bilingual source files",
    fullReportTitle: "Full NV_SOC engineering report",
    fullReportDesc: "14-page technical report and evidence matrix",
    resumeTitle: "NVIDIA SoC resume",
    resumeDesc: "One-page ATS resume · engineering evidence",
    workflowTitle: "How I turn complex systems into verifiable evidence",
    workflow1Title: "Define the contract",
    workflow1Body: "Freeze the register map, handshake, length units, error semantics, and reset defaults first.",
    workflow2Title: "Break it deterministically",
    workflow2Body: "Use fault injection, timeouts, backpressure, and negative vectors to make failure reproducible.",
    workflow3Title: "Recover statefully",
    workflow3Body: "Capture crash context, block, reset, reinitialize, and prove that the next valid job succeeds.",
    workflow4Title: "Report the boundary",
    workflow4Body: "Separate simulation, implementation, board measurement, estimates, and unknowns.",
    contactTitle: "Need an engineer who can debug across RTL, firmware, and boards?",
    contactLead: "I am seeking new-college-graduate roles in SoC system software, FPGA RTL/verification, or board design.",
    footerEvidence: "Evidence baseline",
    footerNote: "Measured claims retain their stated engineering boundaries.",
    backTop: "Back to top ↑"
  }
};

const languageButtons = [...document.querySelectorAll("[data-language]")];
const translatable = [...document.querySelectorAll("[data-i18n]")];
const languageImages = [...document.querySelectorAll(".language-image")];

function setLanguage(language) {
  const next = copy[language] ? language : "zh";
  document.documentElement.lang = next === "zh" ? "zh-Hant" : "en";

  translatable.forEach((element) => {
    const value = copy[next][element.dataset.i18n];
    if (typeof value === "string") element.textContent = value;
  });

  languageImages.forEach((image) => {
    const nextSource = next === "zh" ? image.dataset.srcZh : image.dataset.srcEn;
    if (nextSource) image.src = nextSource;
  });

  languageButtons.forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.language === next));
  });

  try { localStorage.setItem("portfolio-language", next); } catch (_) { /* file:// privacy mode */ }
}

languageButtons.forEach((button) => {
  button.addEventListener("click", () => setLanguage(button.dataset.language));
});

let initialLanguage = "zh";
try { initialLanguage = localStorage.getItem("portfolio-language") || "zh"; } catch (_) { /* file:// privacy mode */ }
setLanguage(initialLanguage);

const navToggle = document.querySelector(".nav-toggle");
const siteNav = document.querySelector(".site-nav");

navToggle?.addEventListener("click", () => {
  const open = navToggle.getAttribute("aria-expanded") !== "true";
  navToggle.setAttribute("aria-expanded", String(open));
  siteNav?.classList.toggle("is-open", open);
});

siteNav?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navToggle?.setAttribute("aria-expanded", "false");
    siteNav.classList.remove("is-open");
  });
});

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const revealItems = [...document.querySelectorAll(".reveal")];

if (reduceMotion || !("IntersectionObserver" in window)) {
  revealItems.forEach((item) => item.classList.add("is-visible"));
} else {
  const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-visible");
      observer.unobserve(entry.target);
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -6%" });
  revealItems.forEach((item) => revealObserver.observe(item));
}

const sections = [...document.querySelectorAll("main section[id]")];
const navLinks = [...document.querySelectorAll(".site-nav a")];

if ("IntersectionObserver" in window) {
  const sectionObserver = new IntersectionObserver((entries) => {
    const visible = entries.filter((entry) => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
    if (!visible) return;
    navLinks.forEach((link) => {
      link.toggleAttribute("aria-current", link.getAttribute("href") === `#${visible.target.id}`);
    });
  }, { threshold: [0.2, 0.45, 0.7], rootMargin: "-25% 0px -55%" });
  sections.forEach((section) => sectionObserver.observe(section));
}
