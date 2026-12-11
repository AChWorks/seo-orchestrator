# Search performance

Use this route to explain organic performance and identify opportunities. Apply the shared evidence rules before interpreting the numbers.

## Establish a comparable view

1. Confirm the property, priority URLs or segment, goal, and metric. Use closed comparison windows in the source timezone, close in length and aligned for weekday or season when that matters. Separate organic search traffic from other channels. Keep GSC search types, GA4 segment definitions, attribution, and order scope visible when relevant.
2. Check an applicable first-party aggregate and the relevant details. Segment by date and by page, query, device, country, or search appearance where the question warrants it. For a site-wide problem, locate the main affected periods and page groups before sampling URLs.
3. Quantify change in absolute terms and in percentage or percentage points as applicable. A percentage change from zero has no finite denominator. Compare enough periods to assess normal variance when the data supports it.

## Test competing explanations

| Observed pattern | Useful next check |
|---|---|
| Impressions fall at stable reported position | Compare affected query groups, demand or seasonality indicators, coverage, brand mix, and whether a query/page set dropped out. |
| Average position or clicks fall | Compare stable query and page cohorts, SERP composition and competitors, recent releases, URL migration, canonical and index status. Average position can reflect changed query mix. |
| Aggregate CTR falls at similar position | Segment by query, page, device, country, and search appearance as useful. Check whether group weights changed before assuming titles or snippets lost appeal. |
| Search clicks hold steady while Analytics events decline | Compare the matched landing-page cohort, channel grouping, consent and event definitions, deployment or tag history, and independently recorded orders where available. |
| Loss is concentrated by page type or near a release | Ask technical SEO to inspect samples from affected and unaffected groups. Use matched historical signals where available. |

For a mix check, use comparable, non-overlapping groups with a baseline CTR and apply each rate to the group's current impressions. Report matched coverage against comparable totals in both windows. The change from matched baseline clicks to expected current clicks reflects volume and mix at baseline rates. The change from expected to observed current clicks reflects within-group rate changes in the matched set. When the aggregate and detail have compatible scope and counting rules, report the unmatched difference as a residual. Use a residual as a counterfactual group only with evidence that its membership is comparable across windows. Use comparable controls where available. An update announcement or release timestamp alone is insufficient to identify cause.

## Recommend an opportunity

- Look for relevant queries with meaningful observed visibility, plausible improvements, and a page that can satisfy their intent. Use the site's baseline and business value to choose thresholds and priority. Check SERP usefulness and current page content before suggesting a title or a rewrite.
- When several pages receive impressions for one query, inspect paired query-page views, trends over time, planned intent, and the search results. Distinguish a stable primary page plus coverage from genuine competition. Hand off a proposed merge or canonical change only when the evidence warrants it.
- Estimate potential outcomes only with explicit assumptions and scope. Report measured performance independently of any estimate.

Return the change, contributing segments, leading explanation and alternatives, missing evidence that could change the decision, and the first check or action. For ongoing monitoring or portfolio reports, use [Planning and reporting](planning-and-reporting.md). [Google traffic-drop guidance](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
