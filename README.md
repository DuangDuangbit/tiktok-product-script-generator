# TikTok Product Script Generator

一个用于生成、检查和优化 TikTok Shop 商品带货短视频脚本的 Codex Skill，适合跨境电商卖家、达人合作、联盟带货、UGC 广告、短视频投放和 AI 视频生成工作流。

它可以根据商品信息、目标人群、卖点、价格优惠、使用场景和转化目标，输出更适合 TikTok 内容生态的开头三秒钩子、口播脚本、分镜、字幕、CTA、达人 brief 和 AI 视频生成提示词。

This Codex skill generates, audits, and improves TikTok Shop product-selling video scripts for ecommerce, affiliate, UGC, creator, short video, AI video, and ad creative workflows.

## What It Does

- Creates TikTok Shop product-selling scripts with strong 0-3 second hooks
- Produces UGC-style, creator-style, affiliate, ad, and AI video-ready scripts
- Builds practical shot lists, voiceover lines, captions, CTAs, and video-generation prompts
- Audits scripts for clarity, conversion intent, compliance risk, and production usability
- Defaults to Simplified Chinese output unless English or bilingual output is requested

## Author

L@

## Install

Copy this folder into your Codex skills directory:

```powershell
Copy-Item -Recurse .\tiktok-product-script-generator "$env:USERPROFILE\.codex\skills\"
```

Then start a new Codex session or reload skills. Trigger it with phrases such as:

- TikTok product script
- TikTok Shop video script
- UGC ad script
- product selling video
- opening hook
- AI video prompt
- 带货脚本
- 短视频脚本
- 爆款脚本
- 开头三秒
- 钩子
- 卖点

## How to Use

After installation, provide product information and ask Codex for the script format you need.

Useful product details include:

- Product name and category
- Target country or language
- Target audience and pain point
- Main selling points and differentiators
- Price, discount, bundle, or free-shipping offer
- Proof such as reviews, before/after results, tests, or demos
- Desired video length such as 15s, 30s, 45s, or 60s
- Desired style such as UGC, creator review, problem-solution, comparison, listicle, or AI video

Example prompts:

```text
帮我为这个产品写 5 个 TikTok Shop 带货脚本，要求每个都有开头三秒钩子、分镜、口播、字幕和 CTA。
```

```text
Create a 30-second UGC ad script for this product, including hook options, shot list, voiceover, captions, CTA, and AI video prompt.
```

```text
把下面这个脚本优化成更适合 TikTok 的短视频带货脚本，并指出合规风险和转化弱点。
```

## GitHub Upload and Commit

If you are uploading this skill through the GitHub website:

1. Create a repository named `tiktok-product-script-generator`.
2. Open the empty repository and choose `uploading an existing file`.
3. Upload the contents of this folder, not the parent folder itself.
4. Include `.gitignore`, `README.md`, `SKILL.md`, `agents`, `assets`, `references`, and `scripts`.
5. Use this commit message:

```text
Add TikTok product script generator skill
```

Recommended repository description:

```text
用于生成和优化 TikTok Shop 商品带货短视频脚本的 Codex Skill，支持开头三秒钩子、UGC 广告脚本、达人 brief、分镜、字幕、CTA 和 AI 视频生成提示词。
```

## Optional Validation Script

For structured JSON outputs, the skill can use:

```powershell
python .\scripts\validate_script_json.py .\script-output.json
```

## Files

- `SKILL.md`: main skill instructions
- `scripts/validate_script_json.py`: structured output validator
- `references/`: hook library, script frameworks, research basis, compliance notes, and video-generation specs
- `assets/`: sample product brief and output schema
- `agents/openai.yaml`: display metadata
