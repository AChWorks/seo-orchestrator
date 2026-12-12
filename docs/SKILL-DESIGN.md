# Proposed SEO Skill design

December 11, 2026. Design baseline for the first Skill package.

## Recommendation

Package one installable Skill as [`seo-orchestrator`](../skill/SKILL.md). Its `SKILL.md` identifies the requested deliverable, establishes scope, and loads the references needed for the task. Seven reference files hold the specialist methods and common evidence rules. A single request can combine technical SEO, performance analysis, search research, and content. The entry point synthesizes the relevant findings into one response or report.

The Skill should handle individual URLs, entire projects, and client portfolios. A narrow question needs only the relevant guidance. For work that depends on real data, discover and use a suitable authorized source. Treat provider names as examples and use the available tool descriptions, schemas, and responses to establish actual capabilities. Start evaluation with fixtures and later validate on an authorized property. Follow the [project language convention](https://github.com/AChWorks/ach-seo-suite/blob/main/docs/PROJECT-SPEC.md#documentation-language-and-multilingual-use). [Project purpose](https://github.com/AChWorks/ach-seo-suite/blob/main/docs/PROJECT-SPEC.md) · [Research and evidence](SKILL-RESEARCH.md)

## Entry point

| Section of `SKILL.md` | Responsibility |
|---|---|
| **Description and activation** | Use a discoverable name and description with realistic requests such as "Why did clicks fall?", "Is this page indexable?", and "We need new content for this category." Identify whether the user wants an explanation or a specific action. |
| **Goal, scope, and deliverable** | Recover the relevant domain or property, whether the work concerns one page or the whole site, the user's goal, applicable market and language, and the intended deliverable. Ask a follow-up only when material uncertainty remains after safe discovery. |
| **Ownership and composition** | The [entry point](../skill/SKILL.md#ownership-and-composition) owns standalone versus assigned work, optional specialist selection, reuse, and return to the established decision owner. |
| **Routing and reference loading** | Choose a primary workflow for each deliverable. Load an additional reference when it supplies necessary evidence or produces a required outcome. For combined requests, share applicable evidence across workflows. |
| **Evidence collection and validation** | For data-dependent work, apply the tools and evidence reference. Discover a suitable capability, verify scope and access, and use the best available source. Choose a fallback based on what can still be established. |
| **Output, review, and completion** | Match the response to the request, review claims and proposed actions, and include a verification method for important findings. Handle recommendations, drafts, and actual changes according to the user's authorization. Load the planning and reporting reference for sitewide overviews, formal reports, or explicit review requests. |

A question about the canonical on one URL generally needs only technical SEO and the relevant evidence rules. For a decline after a migration, performance analysis identifies where the decline occurred and the technical workflow checks for causes on the affected URLs.

## Reference ownership

Paths are relative to the Skill package. Numbers refer to the [14-capability catalog](WORKFLOWS.md#proposed-catalog-14-capabilities).

| File | Contents | Catalog |
|---|---|---|
| `references/evidence-and-tools.md` | Select a capability based on the question. Discover tools and validate target, access, freshness, coverage, errors, empty responses, and partial data. Define shared rules for source identity, client scope, locale, data types, call costs and evidence continuity. | Shared |
| `references/planning-and-reporting.md` | Start a broad site review with an in-chat overview. Turn business goals into plans, compare options, prioritize actions, and report on a single project or portfolio. Guide audience-appropriate presentation, independent review where needed, and measurement after changes. | 1, 11, 12 |
| `references/search-performance.md` | Diagnose organic gains and declines, striking-distance opportunities, page overlap, and changes in demand, CTR, device mix, and country mix. Evaluate organic acquisition and business outcomes. Relate Search Console, Analytics, and actual orders when scope and grain are compatible. | 2, analytical aspects of 7 and 13 |
| `references/technical-seo.md` | Audit single URLs or sites. Cover discovery, crawling, indexing, rendering, HTTP, canonicals, redirects, sitemaps, internal link discoverability, Schema, performance, and migrations. Add technical checks for storefront categories, products, facets, and regional variants where applicable. | 3, technical aspects of 9 and 13 |
| `references/search-research.md` | Research search intent, SERPs, demand, keyword clusters, page mapping, search competitors, coverage gaps, backlinks, and credible outreach opportunities. Include language- and market-specific checks for Persian, international, and local search. | 4, 8, off-site aspects of 9 and 14 |
| `references/content.md` | Plan content and produce briefs, drafts, and refreshes. Verify claims and sources, recommend titles and descriptions, and select contextually appropriate internal links. Apply the relevant checks for categories, product pages, and local service pages. | 5, 6, 7, content aspects of 9, 13, and 14 |
| `references/ai-visibility.md` | Observe mentions and citations on a particular engine or surface. Design neutral, comparable prompts and check observation quality and coverage. Distinguish brand mentions, site citations, and traffic. Route required content or crawl work to the owning reference. | 10 |

The technical reference owns whether an internal link exists and can be crawled. Content owns anchor text and contextually helpful destinations. Search research owns links and mentions from other sites. Local and ecommerce work use the workflow that answers the question. For example, planning a local landing page involves research and content. Diagnosing indexed facet URLs involves technical SEO.

Give each reference four pieces of information. State when to use it, what evidence it needs, how to analyze that evidence, and what makes the result verifiable. Keep shared rules in one place. Select output formats, calculation tools, and crawl methods based on the environment. Reuse compatible capabilities according to the entry point; the catalog gives illustrative capability roles, not required dependencies. [Workflow catalog](WORKFLOWS.md)

## Shared workflow

1. **Identify the decision or output.** A diagnosis, explanation, plan, draft, and live change require different work. Match the scope to the request.
2. **Choose evidence that can support the claim.** Diagnosing a decline takes time-series data and checks for competing explanations. Checking whether a page renders an element takes an appropriate rendered observation. A tool failure can leave one part of the question open while other parts remain answerable.
3. **Discover and use the source.** Identify available sources in the current session. Verify project identity before accessing private data. Reuse valid evidence from other workflows when scope and freshness match. Use an authorized, ready tool directly.
4. **Share the minimum context across workflows.** Follow the evidence reference for scoped handoffs and the entry point for specialist selection and ownership. A technical check can reuse an existing crawl and render fresh samples when needed.
5. **Verify the requested deliverable.** A brief answer, remediation plan, and formal report each require a suitable level of evidence and detail. State the level of confidence in causal or impact claims and how to verify them. Apply the authority required for actions affecting a site, account, or published report.

The [tool selection contract](SKILL-RESEARCH.md#tool-selection-contract) covers partial results, errors, costs, and evidence validation in detail. This design assigns ownership for applying those rules.

## Additional scenario walkthroughs

These are hypothetical cases used to review the design. Three calculations are documented separately below.

| Request and context | Workflow | Expected behavior |
|---|---|---|
| "What's the difference between a canonical and a redirect?" No site context is needed. | Direct explanation, with the technical reference if details are needed | Explain the difference with an example. Keep the scope educational. |
| "Check our new Persian-language site before launch." An authorized preview is available and the site has no Search Console data yet. | Technical SEO, plus launch planning if requested | Compare expected staging and production controls, important routes, canonicals, sitemaps, and internal links. Confirm live indexing from post-launch evidence. Provide checks for before and after the release. |
| "Overall CTR fell from 5.5% to 4.25%. Should we rewrite the titles?" Mobile and desktop CTR are each unchanged. | Performance, with content only if page or query evidence warrants it | Quantify the change in device mix. A title rewrite needs evidence beyond the aggregate CTR drop. |
| "Organic sales fell." Clicks and recorded orders for the same synthetic cohort are stable, while the purchase event count declined. | Performance with authorized analytics or order data | Show the discrepancy between events and orders. Check or recommend checking event definitions, counting, and attribution. The available data shows stable recorded orders. |
| "Should we block ecommerce filters?" Some brand filters form useful landing pages. Some size or color combinations are empty. | Technical SEO and search research for relevant page families | Assess intent, examples, URL behavior, and likely impact by family. Match crawl and index recommendations to the goal for each group. |
| "Give me a keyword map for Persian speakers in Iran and Germany." A vendor has volume for only one market, and queries vary in spelling. | Search research, with content if a brief is requested | Keep the original query, normalized alias, and country traceable. Mark the uncovered market accordingly. Base page mapping on observed intent. |
| "Write a product comparison." The brief mentions first-hand testing without supporting evidence. | Content, with research for material claims | Source product facts and identify claims that need evidence. Keep the draft usable without attributing unverified experience to the author. |
| "Should we create a landing page for every surrounding city?" The business operates from one location and serves several cities. | Local research and content, with technical SEO if page architecture is in scope | Check genuine service coverage, variations in demand, and what would make each page useful. With limited evidence, consider one accurate coverage page or targeted research. |
| "Review competitor backlinks and draft an outreach message." Competitor data consists of vendor estimates. | Off-site research and content for the draft | Present relevant candidates, supporting evidence, and a draft. Sending, publishing, or purchasing is a separate action. |
| "Put two client reports side by side." Both sites have a `/pricing` path. | Reporting and performance analysis | Join data by client or property as well as path. Make each client's evidence and the denominators of any valid portfolio aggregates traceable. |
| "Why does ChatGPT cite a competitor?" Only a few samples from that engine and a set of Google results are available. | AI visibility, with content or technical SEO where supported | Inspect actual ChatGPT runs with the prompt, time, market, and cited URLs. Use Google results as complementary context. Recommend a specific, verifiable investigation into a content or access gap. |

### Executed calculations

Three checks used synthetic data. They validate the arithmetic and join behavior described here. Evaluating how an agent follows the proposed Skill remains a separate task.

| Fixture | Observed result | Design implication |
|---|---|---|
| Device mix | Overall CTR started at 5.5%, with mobile at 3% and desktop at 8%. Both device rates stayed constant as overall CTR fell to 4.25%. Applying the prior device rates to the new impression counts predicts 85 clicks, matching the 85 synthetic clicks. | Check for changes in group mix before recommending titles on the basis of aggregate CTR. |
| Purchase events and orders | The change was 0 clicks, minus 13 purchase events, and 0 orders for the same synthetic cohort. | Evaluate changes in recorded events and orders independently. Evidence from event configuration or data collection is needed to explain the discrepancy. |
| Client portfolio join | Joining by path alone returned four rows. Joining by client scope and path returned two matching rows. | Preserve project identity during collection and joins, including when the final report presents projects side by side. |

## Base acceptance criteria

- For narrow requests, load the relevant reference. For combined requests, reuse evidence where its scope and freshness match.
- Compare the same scenario using equivalent data from an authorized tool and an uploaded export. Expect consistent conclusions within shared coverage. Explain differences when source types or coverage differ.
- Include natural Persian and English prompts, a narrow question, a similar out-of-scope prompt, a required capability that is unavailable, a wrong property, partial data, a multi-client report, and an operation that incurs costs or writes data.
- Include assigned work, standalone non-selection, explicit compatible selection, reuse, unavailable/new specialists, return of results, and effect-specific authority in the existing [evaluation cases](../evals/README.md).
- Evaluate the chosen route, tool calls, evidence scope, numerical accuracy, and deliverable. Use equivalent inputs, model, and tools for comparisons against a no-Skill baseline or an earlier version. Treat agent behavior tests and validation on a real site as separate sources of evidence. [Evaluation plan and research scenarios](SKILL-RESEARCH.md#skill-evaluation)

Start implementation with the entry point and the shared evidence and tools contract. Give each reference in the table ownership of its method. For combined requests, the entry point coordinates those methods. Add ecommerce, local, and regional examples to the references that own their decisions. The base package is evaluable when it can turn ordinary requests into supported outputs and respond correctly to missing evidence or out-of-scope data.
