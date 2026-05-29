---
name: tiktok-product-script-generator
description: >-
  generate, audit, and improve tiktok shop product-selling video scripts for ecommerce, affiliate, ugc, creator, short video, ai video, and ad creative workflows. use when the user asks for a script, tiktok script, product script, shoppable video script, short video script, ugc ad, influencer script, creator brief, hook, opening hook, three-second hook, video generation prompt, product video, product selling video, tiktok shop video, or ad script. also use for chinese trigger intents encoded as unicode escapes including \u811a\u672c, \u5e26\u8d27, \u77ed\u89c6\u9891\u811a\u672c, \u7206\u6b3e\u811a\u672c, \u5f00\u5934\u4e09\u79d2, \u94a9\u5b50, \u5356\u70b9, \u8f6c\u5316, \u79cd\u8349, \u89c6\u9891\u751f\u6210. default to simplified chinese output unless the user requests english or bilingual output.
---

# TikTok Product Script Generator

Author: L@

## Purpose

Create TikTok Shop and ecommerce product-selling video scripts that are ready for human shooting or AI video generation. Optimize especially for the first 0-3 seconds, clear product value, believable demonstration, natural UGC tone, and conversion intent.

This skill must produce practical scripts, not generic marketing copy. Every script should be easy to turn into video shots, voiceover, captions, and video-generation prompts.

## Encoding and Mojibake Rules

- Keep bundled skill files ASCII-safe to avoid Windows/Codex terminal mojibake.
- Default final answers to Simplified Chinese unless the user asks for English or bilingual output.
- Never output mojibake or corrupted text. If source text contains patterns such as "\u00c3", "\u00c2", "\ufffd", "\u951f\u65a4\u62f7", or unreadable mixed characters, state that the input appears corrupted and ask the user to resend it as UTF-8 text or a clean screenshot.
- If writing files or JSON, use UTF-8. For JSON intended for terminals, prefer escaped Unicode unless the user explicitly wants raw Chinese.

## Trigger and Intent Cues

Use this skill when the user mentions any of these intents:

- script, scripts, tiktok script, video script, ad script, product script
- product selling, shoppable video, tiktok shop, ecommerce video, affiliate video
- ugc, creator script, influencer script, ai video script, video generation prompt
- hook, opening hook, first 3 seconds, three-second hook, scroll-stopping hook
- chinese trigger intents encoded as unicode escapes: \u811a\u672c, \u5e26\u8d27, \u7206\u6b3e, \u79cd\u8349, \u5356\u8d27, \u5356\u70b9, \u94a9\u5b50, \u5f00\u5934\u4e09\u79d2, \u8f6c\u5316, \u89c6\u9891\u751f\u6210, \u77ed\u89c6\u9891, \u5e7f\u544a\u811a\u672c.

## Inputs to Collect

If the user already provides enough details, do not ask follow-up questions before drafting. If important context is missing, make reasonable assumptions and list them.

Useful inputs:

- product name and category
- target country or language
- target audience and pain point
- main selling points
- differentiators vs competitors
- price, offer, discount, bundle, or free shipping
- product proof: reviews, before/after, demo result, certification, test data
- usage steps and scenes
- restrictions: banned claims, brand tone, platform rules
- desired video length: 15s, 20s, 30s, 45s, 60s
- desired style: ugc, founder story, expert demo, street interview, listicle, problem-solution, comparison, live teaser, ai avatar, cinematic product demo
- video-generation needs: shot list, visual prompts, camera movement, props, subtitles, voiceover, negative prompts

## Core Workflow

### 1. Understand Product and Buyer Tension

Identify:

- who is buying
- what problem or desire triggers the purchase
- what belief blocks purchase
- what proof removes doubt
- what visual demonstration can be shown quickly
- what single message should dominate the script

### 2. Select Script Angle

Choose 1-3 suitable angles from references/script-frameworks.md. Prefer variety when generating multiple scripts.

Common angles:

- pain point to solution
- before/after transformation
- surprising demo
- mistake warning
- objection handling
- comparison against old method or competitor type
- creator personal review
- founder story
- social proof
- gift or seasonal scenario
- price/value anchor
- routine upgrade
- niche community language

### 3. Build the First 0-3 Seconds First

The opening must be the strongest part. It should include at least one of:

- visible product action or result
- direct pain point
- curiosity gap
- pattern interrupt
- strong visual contrast
- objection reversal
- surprising claim that can be demonstrated
- scenario the buyer recognizes immediately

Never start with slow brand introductions, generic greetings, or vague statements.

### 4. Create the Script Structure

For each script, include:

- title or angle
- target audience
- hook type
- duration
- 0-3s opening
- shot-by-shot script with time ranges
- voiceover
- on-screen text
- visual direction
- product action or demonstration
- CTA
- reason this script should work
- video-generation notes if requested

### 5. Prepare for Video Generation

When the user says the script will be used for video generation, include a structured table or JSON-ready block with:

- scene_id
- time_range
- visual_prompt
- voiceover
- on_screen_text
- camera_direction
- action
- props
- transition
- audio_or_sfx
- caption
- negative_prompt

Consult references/video-generation-spec.md.

### 6. Quality Check

Before final output, verify:

- the first 3 seconds are specific and visual
- every claim is supportable from the user's input or clearly marked as a placeholder
- the script has a logical flow from attention to desire to proof to CTA
- the CTA matches TikTok Shop behavior
- no fake reviews, fake scarcity, fake certifications, or unsupported medical/financial claims
- no mojibake or corrupted characters
- the output language matches the user request

## Reference Files

Load these only when relevant:

- references/research-basis.md: current research and platform-informed principles used by this skill.
- references/hook-library.md: hook families and reusable opening patterns.
- references/script-frameworks.md: proven script structures for product-selling videos.
- references/video-generation-spec.md: scene-level output schema for AI video generation.
- references/compliance-and-quality.md: safety, claim, and quality rules.

## Helper Script

Use scripts/validate_script_json.py when the user asks for JSON output validation or when a video-generation JSON file needs checking.

Example:

```bash
python scripts/validate_script_json.py output.json
```

Use `--allow-unicode-output` only when the terminal can display UTF-8 correctly.

## Output Modes

### Standard Script Mode

Use when the user asks for a normal product video script.

Return:

1. product analysis assumptions
2. 3-10 hook options
3. recommended script angle
4. complete script
5. shot list
6. CTA options
7. optimization notes

### Multi-Variant Mode

Use when the user asks for multiple scripts or A/B tests.

Return variants with different hook families and angles. Avoid making superficial rewrites.

### Video Generation Mode

Use when the user asks for AI video, video generation, storyboard, prompt, or scene prompts.

Return a shot-by-shot table and, if requested, JSON conforming to references/video-generation-spec.md.

### Audit Mode

Use when the user provides an existing script.

Diagnose:

- hook strength
- product clarity
- proof strength
- pacing
- visual feasibility
- conversion logic
- compliance risks
- revised version

## Default Output Language

- Default: Simplified Chinese.
- If the user writes in English or requests English, output English.
- If the user asks for bilingual, provide Chinese first, then English.

## Final Reminder

Author: L@
