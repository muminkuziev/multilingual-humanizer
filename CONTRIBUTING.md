# Contributing

Thank you for helping make AI text sound human in your language.

## Review an existing pack
1. Read `languages/<code>.md`.
2. Fix anything a native writer would not say, wrong typography, or tells that are missing.
3. In your pull request, say which language you speak natively and what you changed. After two native reviews a pack's `status` can move from "native review recommended" to `v1.x`.

## Add a language
1. Copy `languages/_TEMPLATE.md` to `languages/<ISO 639-1 code>.md` (for example `az.md`, `uk.md`, `ja.md`).
2. Fill every section with examples a native speaker would actually write. Keep the same sales-letter situation in "Before / after" so packs stay comparable.
3. Keep the file under ~250 lines.
4. Run `python3 scripts/check_packs.py`.
5. Add the language to the table in `README.md` and to the `description` list in `SKILL.md`.

## Rules
- Original text only. Do not paste copyrighted style guides.
- No machine-translated packs: a pack must come from, or be checked by, a native speaker.
- Universal patterns (U1–U18) live only in `SKILL.md`; language packs never repeat them, they show the local form.
