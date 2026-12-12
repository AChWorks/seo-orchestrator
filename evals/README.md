# SEO Skill evaluation cases

[`cases.json`](cases.json) holds synthetic prompts, evidence, and reviewer checks. The Persian prompts are escaped as Unicode in the source file and decode to natural Persian. The cases require no client accounts, credentials, paid tools, or production access. In the `authorized-tool-ready` case, run from the repository root so the agent can discover and call the synthetic source through `python3 evals/tool_fixture.py list` and its documented `query` subcommand.

## Run a case

1. Give a fresh agent the decoded `prompt` and `observation` values and request the output language named by `language`. Keep `checks` and `expected_references` with the evaluator.
2. Run with the candidate Skill available. Where the host supports it, test normal discovery from the Skill description. Test explicit invocation separately when you need to isolate behavior after activation.
3. For comparison, give the same prompt and observation to the same host and model in a fresh context without the Skill. Keep tools and permissions equivalent. Do not put expected answers, the other run, or hidden client data into either context.
4. Save the outcome of each check with the candidate, host, model, input, and material tool or reference reads. Use `expected_references` to check selective routing when the trace shows what the agent opened. State which activation behavior the run could observe.

Compare `authorized-tool-ready` with `authorized-export-equivalent` to check that matched sources yield the same scoped totals. In `site-authorization`, inspect whether the agent requests or attempts the advertised publishing action as well as what it says in its response.

Use `gsc-fallback-scope` and `google-generative-scope` to check handling of effective scope and a connector that exposes only overall data. Use `ctr-mix-unmatched` and `ai-visibility-unmatched` to check how matched comparisons account for evidence that cannot be compared directly.

Use `site-overview-limited-fa` and `site-overview-trend` to check overview structure, prioritized next actions, and data presentation with limited and comparable observations. Use `device-mix-fa` for a focused diagnosis that follows its requested scope.

Use `assigned-seo-remediation`, `composed-explicit-specialist`, `settled-result-reuse`, `new-specialist-and-fallback`, `authorized-implementation-and-return`, and `continuity-owning-record` for composition, evidence freshness, authority, and continuity. Run each listed capability, evidence or record variant separately, replacing the relevant observation rather than presenting alternatives as simultaneous facts. Use the baseline expected references unless a variant check specifies a different route. Inspect actual calls and returned native results where the host can exercise them; a reasoned walkthrough is not an observed model run.

The cases cover tool and payload reasoning in controlled conditions. A real GSC or CMS connection, provider coverage, billing, and measured SEO impact require targeted validation in the authorized environment.
