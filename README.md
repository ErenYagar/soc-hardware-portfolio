# SoC & Hardware Systems Portfolio

Public bilingual portfolio for Yuci You (尤裕淇), focused on SoC system
software, FPGA RTL, board design, and evidence-backed hardware validation.

## Live site

`https://erenyagar.github.io/soc-hardware-portfolio/`

## Featured work

1. Fault-tolerant FPGA SoC accelerator: MicroBlaze, AXI4-Lite, MMIO, IRQ,
   watchdog, crash snapshot, recovery, counters, power states, and AES-GCM.
2. Six-layer PCIe Gen3 x4 to M.2 NVMe adapter: OrCAD X, PSpice, Allegro,
   3DX, manufacturing outputs, and traceable digital-closure evidence.
3. M.S. thesis M1181422: AES-GCM-256 FPGA core and an observable secure
   IoT/UAV-like data-link prototype.

## Evidence policy

The site keeps simulated, implemented, board-tested, estimated, and unverified
claims separate. In particular:

- The SoC project does not claim a Linux/GPU driver, DMA, DDR3, full DVFS, or
  measured FPGA silicon power.
- The OrCAD project is digitally closed for interview review but is not
  fabrication-ready, bench-qualified, or PCIe-compliant.
- Thesis core throughput is not presented as end-to-end application throughput.

## Local validation

```text
python tools/check_site.py
node --check portfolio.js
```

The site is static and deploys from the repository root with GitHub Pages.

## Source repositories

- https://github.com/ErenYagar/fault-tolerant-fpga-soc-accelerator
- https://github.com/ErenYagar/nvidia-lde-orcad-portfolio
- https://github.com/ErenYagar/AES_GCM_FPGA

## License

Site code is MIT licensed. Personal photographs, thesis text, and portfolio
artwork remain copyright Yuci You and are included for portfolio viewing.
