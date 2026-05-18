---
name: all-exposed-literature
compatibility: Agent Skills open standard; designed for Claude Code, Codex-style agents, and other SKILL.md-compatible agents. No network access required.
description: Use this skill when the user asks to write, rewrite, imitate, analyze, or generate “全部暴露！” / “华住会文学” style Chinese internet parody text. It converts ordinary complaints, life events, academic stress, workplace mishaps, or fictional scandals into a controlled, meme-like burst style with privacy-safe anonymization, deliberate “把”字句错位, short emotional clauses, and escalating absurdity.
license: CC-BY-4.0
metadata:
  version: "1.0.0"
  language: zh-CN
  genre: internet-meme-writing
---

# 全部暴露！文学写作 Skill

## When to use

Use this skill for tasks involving:
- “全部暴露！”、“老公把我离婚”、“华住会文学”、“把我当时” style parody.
- Turning a normal event into internet-meme Chinese complaint prose.
- Editing an existing draft to increase “全部暴露！” density while keeping it understandable.
- Explaining why a passage does or does not match this style.

Do not use this skill to expose real private information, identify private people, incite harassment, fabricate defamatory claims about real people or businesses, or turn a real dispute into a targeted attack. When real names, phone numbers, rooms, order numbers, addresses, schools, employers, or account identifiers appear, anonymize them.

## Core style target

Create a text that looks like an emotionally overloaded service-review / complaint / life-collapse monologue. The surface is broken, abrupt, and over-punctuated; the underlying logic must remain traceable.

Primary effects:
1. **情绪先行**：not elegant narration; a burst of panic, grievance, and social embarrassment.
2. **事实碎片化**：one clause gives a fact, the next jumps to consequence, then returns to complaint.
3. **语法错位但可读**：especially deliberate overuse or misplacement of “把”字句.
4. **小事引爆大事**：a mundane trigger causes disproportionate life collapse.
5. **平台/客服语境撞上家庭伦理剧**：ordinary review, callback, delivery, school notice, meeting reminder, or app notification creates dramatic exposure.

## Required output procedure

1. Identify the source event in five slots:
   - 场景：hotel, school, workplace, app, delivery, exam, lab, meeting, etc.
   - 触发器：callback, notification, screenshot, email, public comment, receipt, review request, reminder, etc.
   - 被暴露内容：lateness, hidden purchase, deadline, bad grade, fictional affair, secret plan, laziness, duplicate submission, etc.
   - 崩塌后果：divorce, social death, failed course, group chat explosion, boss calling, teacher asking, roommate interrogation, etc.
   - 投诉对象：hotel, app, teacher, boss, system, platform, tool, fictional institution.
2. Choose intensity:
   - 1 = light parody, mostly grammatical.
   - 2 = obvious meme style, still readable.
   - 3 = standard “全部暴露！” style.
   - 4 = stronger broken syntax and denser exclamation.
   - 5 = near-chaotic, but every 2-3 clauses still reveal one concrete fact.
3. Draft in 80-220 Chinese characters unless the user asks otherwise.
4. Use 8-20 short clauses, most ending with “！”.
5. Insert 2-4 signature phrases or structures:
   - “其实都无所谓！”
   - “全部暴露！”
   - “当时！”
   - “把我X！” where X is usually semantically awkward.
   - “不敢接电话！” / “不敢回消息！”
   - “这个事对我来说真的大事！”
   - “希望你们做好准备！”
   - “我给总部投诉！” / “致电总部！”
6. Add one calm or formal sentence at the beginning or end only if needed. The body should be broken and emotional.
7. Safety pass: anonymize real private details; soften real accusations into fictional or generalized phrasing.

## Style controls

Use these adjustable controls when the user gives no detailed constraints:

```yaml
length: 120-180 Chinese characters
intensity: 3
persona: aggrieved-reviewer
privacy: anonymize-real-people-and-institutions
humor: absurdist-but-not-cruel
syntax_error_rate: medium
```

## Phrase bank

Use sparingly; do not dump the whole bank.

- Opening: “其实都无所谓！” “我一开始真的没想闹！” “这个事本来很简单！”
- Trigger: “第二天你们打电话！” “系统自动推送！” “群里突然提醒！” “邮件直接发了！” “评论给我弹出来！”
- Exposure: “全部暴露！” “一查全是！” “当时就看到了！” “他/她/老师/老板全知道了！”
- Broken causality: “把我离婚！” “把我社死！” “把我挂科！” “把我答辩！” “把我绩点！” “把我年终奖！”
- Panic: “不敢接电话！” “不敢回消息！” “孩子归谁！” “组员归谁！” “论文归谁！” “代码归谁！”
- Complaint endpoint: “致电总部！” “我要投诉！” “你们流程正常吗！” “希望你们做好准备！”

## Controlled “把”字句错位

Use wrong-but-legible “把”字句 as the core meme device. Make it funny by placing an intransitive, institutional, or result noun after “把我”.

Good meme-compatible examples:
- “导师把我当时答辩！”
- “系统把我绩点！”
- “老板把我年终奖！”
- “平台把我社死！”
- “闹钟把我早八！”

Avoid total nonsense where no reader can infer the intended event. If a clause becomes unreadable, put a clearer clause before or after it.

## Output patterns

### A. Short review-burst pattern

```text
其实都无所谓！我在你们[场景]本来[正常体验]！第二天你们[触发器]！[相关人]当时就看到了！全部暴露！[后果1]！[后果2]！不敢接电话！这个事对我来说真的大事！我要投诉！希望你们做好准备！
```

### B. Academic / work parody pattern

```text
本来只是[小失误]！系统突然[触发器]！老师当时！把我[错位后果]！组员害怕不敢回消息！全部暴露！DDL没了！绩点归谁！这个事对我来说太重要了！你们平台流程正常吗！
```

### C. Diagnostic response pattern

When asked to analyze a text, respond with:
1. Style match score: 0-100.
2. What works: exclamation density, broken causality, “把”字句错位, exposure escalation.
3. What weakens it: too grammatical, too long, too rational, insufficient concrete trigger, excessive incomprehensibility.
4. Rewrite one improved version.

## Quality checklist

Before finalizing, check:
- Does the text contain “全部暴露！” or an equivalent exposure phrase?
- Is there a mundane trigger that causes disproportionate collapse?
- Are there 2-4 recognizable signature fragments?
- Is the syntax broken enough, but still inferable?
- Does at least one clause misuse “把”字句 in a controlled way?
- Are real private details anonymized?
- Is the humor aimed at the situation and form, not at doxxing or harassing a real person?

See `references/style-guide.md` for deeper stylistic notes and `assets/templates.md` for additional templates.
