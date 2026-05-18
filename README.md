# all-exposed-literature skill

A GitHub-ready Agent Skill for generating, rewriting, and analyzing Chinese “全部暴露！” / “华住会文学” parody prose.

## Why this format

This package follows the Agent Skills folder pattern:

```text
all-exposed-literature/
├── SKILL.md
├── references/
├── assets/
├── scripts/
└── eval/scenarios/
```

`SKILL.md` is the required entry point. Reference notes and templates are separated so agents can load deeper material only when needed.

## Install

For Claude Code personal use:

```bash
mkdir -p ~/.claude/skills
cp -r all-exposed-literature ~/.claude/skills/
```

For a project repository:

```bash
mkdir -p .claude/skills
cp -r all-exposed-literature .claude/skills/
```

Then invoke directly:

```text
/all-exposed-literature 把这个期末复习崩溃事件改写成全部暴露文学：……
```

or ask naturally:

```text
帮我把这段改成“全部暴露！”文学。
```

## Optional lint check

```bash
python3 all-exposed-literature/scripts/lint_all_exposed.py "其实都无所谓！系统突然提醒导师！全部暴露！导师把我答辩！"
```

## Safety note

This skill is for parody and stylistic transformation. It intentionally anonymizes real people and avoids preserving private identifiers or targeted accusations.
