# TikTok Product Script Generator

Codex skill for generating, auditing, and improving TikTok Shop product-selling video scripts for ecommerce, affiliate, UGC, creator, short video, AI video, and ad creative workflows.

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
