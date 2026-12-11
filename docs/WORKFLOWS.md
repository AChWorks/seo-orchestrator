# Proposed reusable workflows and Skill catalog

This catalog maps the first SEO Skill's capabilities. The names below label responsibilities within the package. Existing Data, WordPress, and design capabilities can supply specialist work where they fit.

## Existing installed Skills identified in the discussion

| Skill | Potential role |
|---|---|
| web-perf (Cloudflare) | Web performance, Lighthouse, Core Web Vitals |
| wp-native-builder | Native WordPress implementation and technical corrections |
| product-interface-designer | Landing page, UX, accessibility, CRO; Owner approval for visible changes |
| data/metric-diagnostics | Metric change and traffic decline diagnostics |
| data/build-dashboard | Performance dashboards |
| data/build-report | Client analytical reports |
| data/analyze-data-quality | Data completeness, grain and trustworthy analysis |
| google-sheets | Keyword maps, client metrics, editorial planning |
| google-docs | Drafting/report collaboration |

Other relevant existing capabilities: skill-creator for packaging/validation, github-project-orchestrator for future repository delivery, ach-idea-advisor for unresolved ownership/architecture, existing upstream OpenSEO Skills (not installed/inspected in depth yet). Confirm installed capabilities when resuming.

## Proposed catalog (14 capabilities)

| # | Working name | Core outcome |
|---:|---|---|
| 1 | seo-orchestrator | Master routing, client context, strategy, prioritization, planning, coordination and QA |
| 2 | seo-intelligence | GSC/GA4 analysis; anomaly, traffic/CTR/rank decline and opportunity diagnostics |
| 3 | seo-technical-audit | Crawl/index, status, robots, sitemaps, canonical, redirect, duplicate URLs, Schema, internal architecture, rendering and performance; reproducible evidence |
| 4 | seo-keyword-research | Search intent, SERP evaluation, demand estimates, clustering, mapping, content/keyword gap; Persian and international coverage |
| 5 | seo-content-strategist | Topic clusters, editorial plans, content briefs, audience/journey and topical coverage |
| 6 | seo-content-writer | Helpful original Persian/multilingual expert-led content, real research, facts, citations, draft workflow |
| 7 | seo-content-optimizer | Existing content refresh, metadata, internal links, intent alignment, potential cannibalization and consolidation |
| 8 | seo-competitor-analysis | Actual search competitors, page and content gap, competitive opportunities |
| 9 | seo-link-intelligence | Internal linking, backlink profile, credible outreach opportunities and link risk; no manipulative tactics |
| 10 | seo-ai-visibility | AI Overviews/AI Mode, ChatGPT, Gemini and other engines; observation and reproducible measurement |
| 11 | seo-client-reporting | Evidence-backed portfolio and client reports, outcomes and prioritized next actions |
| 12 | seo-independent-review | Verify sources, metrics, methodological claims, content accuracy and recommended actions; independent when applicable |
| 13 | seo-ecommerce | WooCommerce/store SEO, product/category, facets, duplication, structured data and merchant visibility |
| 14 | seo-local | Local visibility, Google Business Profile and local landing pages; availability by country |

The [proposed Skill design](SKILL-DESIGN.md) maps these capabilities to one entry point and task-specific references, with routing examples and acceptance criteria. Reuse existing tools and Skills where suitable. Apply numerical heuristics only where the client context and evidence justify them.

## Example workflows from the discussion (acceptance scenarios for a future pilot)

1. Portfolio anomaly: inspect all permitted client properties, identify abnormal organic traffic loss, show dates and affected pages/queries, segment demand/rank/CTR/indexing/tracking changes, explain competing hypotheses and next steps.
2. Growth opportunity: find high-impression queries/pages with positions approximately 4–15 (example heuristic, not mandatory threshold), estimate opportunity transparently using evidence and business value; avoid presenting hypothetical clicks as observed results.
3. Site audit: start with an in-chat overview of site status and priorities. Combine relevant crawl, rendered pages, first-party inspection, performance and content evidence. Deduplicate root causes and give affected examples and verification steps.
4. Content brief and draft: combine GSC, keyword/intent evidence, competitor pages and primary facts; identify unique value and audience need; provide original brief, draft, metadata, link suggestions and fact-check status.
5. Content refresh: find previously successful pages that declined, distinguish seasonality and tracking issues, propose meaningful updates and evaluate outcomes after changes.
6. Client report: explain current period and comparative period, performance and business outcomes, completed actions, risks/unknowns and next month's priorities; export to suitable Docs/Sheets/report formats.

Additional proposed workflows: keyword mapping to URLs; technical checks on ecommerce category/product/facet pages; local SEO review; backlink and internal-link opportunity discovery; AI mention/citation tracking; conversion-focused landing page recommendations. Do not turn all of these into separate projects before actual need.

## Proposed client record and data discipline

Per-client identity, permitted domain/property/accounts, locale and audience, business goals and KPI definitions, competitor references, CMS/access constraints, content/brand standards, baseline and comparison windows, source metadata, action history, evidence and owners. Customer data remains in authorized project storage rather than this research repository. Prefer reusable minimal configuration, not a rigid schema before needs are known.

Data validation: distinguish query vs page vs property aggregation, dedupe joins, check availability/partial rows/zero vs missing, sample freshness, normalize URLs and variants carefully, preserve source dimensions. Use actual sales/key events where configured; report limitations if tracking/consent/attribution are incomplete.

## Automation candidates (not activated)

- Portfolio monitoring and anomaly alerts for organic metrics.
- Periodic technical checks and regression/issue monitoring.
- Opportunity, content decay, rank/competitor and AI visibility reviews.
- Recurring client reporting and action follow-up.

Cadence, permissions, credentials, vendor cost and alert tolerances to be decided from the real workflow. Avoid noisy alerts, costly repeated crawls, automatic public posting and cross-client exposure. Review outputs before consequential action. No schedule or automation has been created.
