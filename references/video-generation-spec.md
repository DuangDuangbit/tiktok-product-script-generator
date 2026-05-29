# Video Generation Specification

Author: L@

Use this specification when the user asks for scripts intended for AI video generation, storyboard generation, avatar videos, or shot-by-shot production.

## Required Scene Fields

Each scene should include:

- scene_id: stable integer or string id
- time_range: e.g. "0-3s"
- objective: what this scene must achieve
- visual_prompt: detailed scene prompt for video generation
- voiceover: spoken line
- on_screen_text: subtitle or key text overlay
- camera_direction: framing and camera movement
- action: what happens visually
- product_visibility: how the product appears
- props: relevant objects
- environment: location or background
- transition: cut, match cut, zoom, wipe, jump cut, before/after reveal
- audio_or_sfx: music, silence, click, pop, whoosh, unboxing sound
- caption: social caption line if needed
- negative_prompt: what to avoid
- compliance_notes: claim or proof guardrails

## JSON Root Format

Recommended JSON root:

```json
{
  "language": "zh-cn",
  "author": "L@",
  "product": {
    "name": "",
    "category": "",
    "target_audience": "",
    "main_selling_points": [],
    "proof_available": [],
    "offer": ""
  },
  "script_variants": [
    {
      "variant_id": "a",
      "angle": "",
      "hook_type": "",
      "duration_seconds": 30,
      "first_three_seconds": {
        "hook_text": "",
        "visual_first_frame": "",
        "viewer_reason_to_continue": ""
      },
      "scenes": [],
      "cta": "",
      "why_it_should_work": "",
      "risks_or_needed_proof": []
    }
  ]
}
```

## Prompt Writing Rules for AI Video

- Describe visible objects and actions, not abstract marketing feelings.
- Keep each scene focused on one action.
- Mention product size, color, material, and placement if known.
- Avoid impossible transformations unless the product can actually do them.
- Do not ask an AI model to generate brand logos, celebrity likenesses, or fake screenshots unless the user owns or provides them.
- Use negative prompts for common generation issues: distorted hands, warped product, unreadable text, extra fingers, floating objects, wrong logo, unrealistic physics.

## First 3 Seconds for AI Video

The first scene should include:

- a visible problem or result
- close-up product or outcome
- clear on-screen text
- fast action or pattern interrupt
- no long intro

Bad first scene:
- "A beautiful lifestyle shot of the product on a table."

Better first scene:
- "Close-up: a messy drawer is pulled open; items spill out. A hand places the organizer in the drawer. Text overlay: 'This fixed my drawer in 10 seconds.'"

## Shot Density

Recommended:

- 15s video: 4-6 scenes
- 30s video: 6-9 scenes
- 45s video: 8-12 scenes
- 60s video: 10-14 scenes

Use jump cuts and product close-ups to maintain pace.
