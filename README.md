# SaaS, E-Commerce & Self-Hosted Infra Ops Templates

Open-source, copy-paste specs, CSV audit templates, Python QA helpers, and production-hardened Docker Compose stacks maintained by **[InfraMath](https://inframath.com)** and **[SaaSSizing](https://saassizing.com)**.

Every template below pairs with a **100% free, zero-login, browser-local visual tool** so you can inspect results visually without uploading private files to any third-party server.

## Quick Directory

| Folder | What's Inside | Interactive Visual Tool (Free, Browser-Local) |
| :--- | :--- | :--- |
| [`app-store-2026/`](./app-store-2026) | Apple Oct 2026 App Store promotional artwork specs (`3840x1646`, `5244x2950`, `3:2`) + Python dimension validator | [App Store 2026 Asset & Safe-Zone Checker](https://inframath.com/app-store-asset-checker) |
| [`wholesale-shrinkflation-audit/`](./wholesale-shrinkflation-audit) | Old vs. New supplier CSV sample sheets + Python hidden case-pack shrinkflation detector | [Supplier Price-List Comparison & Shrinkflation Auditor](https://saassizing.com/supplier-price-list-comparison) |
| [`ecommerce-size-charts/`](./ecommerce-size-charts) | Clean Shopify / Etsy / Amazon CM-to-Inch apparel measurement CSV template + QA rules | [Bulk E-Com Size Chart Generator (Watermark-Free PNG)](https://saassizing.com/bulk-size-chart-generator) |
| [`self-hosted-docker/`](./self-hosted-docker) | Production `n8n` + Postgres & `Ollama` + Open WebUI Docker Compose files + LLM KV-Cache VRAM cheat sheet | [LLM VRAM Calculator](https://inframath.com/llm-vram-calculator) · [n8n VPS Sizer](https://inframath.com/n8n-docker-hosting) |
| [`saas-unit-economics/`](./saas-unit-economics) | Stripe vs. Paddle vs. Lemon Squeezy effective take-rate reference CSV + Apple Podcasts 2026 HLS checklist | [Stripe vs. MoR Fee Calculator](https://saassizing.com/stripe-vs-paddle-vs-lemon-squeezy) · [Apple Podcasts 2026 HLS Checker](https://saassizing.com/apple-podcasts-video-checker) |

## Quick Usage Examples

### 1. Audit Supplier Price Lists for Hidden Case-Pack Cuts
```bash
python3 wholesale-shrinkflation-audit/audit_diff.py \
  wholesale-shrinkflation-audit/old-price-list.csv \
  wholesale-shrinkflation-audit/new-price-list.csv
```
Or drag-and-drop CSVs directly in your browser (zero upload): **[saassizing.com/supplier-price-list-comparison](https://saassizing.com/supplier-price-list-comparison)**

### 2. Validate Apple October 2026 App Store Promotional Artwork Dimensions
```bash
python3 app-store-2026/check_assets.py --spec app-store-2026/apple-oct-2026-specs.json
```
Or preview interactive safe-area overlays & export a proof PNG locally: **[inframath.com/app-store-asset-checker](https://inframath.com/app-store-asset-checker)**

## Related Open-Source Repositories & Benchmark Datasets
- **Open Benchmark Datasets (2026–2027 CSV & JSON)**: [github.com/garryhsu998/open-benchmark-datasets](https://github.com/garryhsu998/open-benchmark-datasets) — machine-readable benchmarks for Cloud GPU $/hr, SaaS Payment/MoR fees, Game Server RAM, and LiFePO4 Power Station AC efficiency.
- **25-Game Server Configs & Firewall Scripts**: [github.com/garryhsu998/game-server-configs](https://github.com/garryhsu998/game-server-configs) ([gamerwin.cloud](https://gamerwin.cloud))
- **Interactive Calculators**: [SaaS Payment & MoR Fee Calculator](https://saassizing.com/payment-fee-calculator) · [LLM VRAM Calculator](https://inframath.com/llm-vram-calculator)

## Published Engineering & Cost Guides

- **[Gamma AI vs PowerPoint & Canva (2026): B2B Pitch Deck Speed & Seat Cost Test](https://saassizing.com/guides/gamma-ai-vs-powerpoint-deck-workflow)** — 2026 benchmark comparing Gamma AI against Microsoft PowerPoint Copilot and Canva Pro for startup pitch decks, client proposals, and B2B sales collateral—time-to-deck and seat economics. ([Free Interactive Tool](https://saassizing.com/saas-stack-budget-calculator))
- **[Best HeyGen Alternatives (2026): Synthesia vs Fliki vs ElevenLabs Workflow](https://inframath.com/guides/best-heygen-alternatives-ai-avatar-video)** — Transparent per-minute cost breakdown of the best HeyGen alternatives in 2026: Synthesia for enterprise talking-head avatars, Fliki for fast faceless AI video, and ElevenLabs for modular pipelines. ([Free Interactive Tool](https://inframath.com/srt-subtitle-merger))

## License
MIT — free to fork, modify, and use in commercial client projects.
