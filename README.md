# SEO Orchestrator

SEO Orchestrator is an Agent Skill for organic search performance, technical SEO, search research, content, AI visibility, and reporting. It works with authorized data, public evidence, and exports, and supports multilingual sites including Persian.

## Install

Download the `seo-orchestrator-v*.zip` asset from [Releases](https://github.com/AChWorks/seo-orchestrator/releases). Import it through the host's Skill upload workflow or extract the `seo-orchestrator/` directory into a supported Skills location. In a Codex project, place it under `.agents/skills/` and invoke `$seo-orchestrator`. Keep `SKILL.md`, references, and assets together. [Codex skill discovery](https://developers.openai.com/codex/skills) · [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

A first request could be “Use SEO Orchestrator to find the biggest evidence-backed SEO opportunity for this site.” Provide a URL, relevant export, or authorized connection when the analysis needs private data.

## Develop and evaluate

The [Skill source](skill/SKILL.md) lives under `skill/`. Codex discovers it from this repository through the symbolic link at `.agents/skills/seo-orchestrator`. For a checkout without symbolic links, install the release asset.

- [Skill design](docs/SKILL-DESIGN.md) and [workflow catalog](docs/WORKFLOWS.md)
- [Research notes](docs/SKILL-RESEARCH.md)
- [Evaluation cases](evals/README.md)
- [Original implementation and review](https://github.com/AChWorks/ach-seo-suite/pull/2)

To rebuild the installable asset from a release tag, archive the `skill` tree and give it the Skill's directory name. The ZIP contains the files imported by a Skill host.

```sh
git archive --format=zip --prefix=seo-orchestrator/ \
  --mtime="$(git log -1 --format=%cI v0.1.0)" \
  --output=seo-orchestrator-v0.1.0.zip v0.1.0:skill
```
