
# Context Engineering (Model-Agnostic)

配布用の最小セットです。**One-Pager → Meeting→Actions → Preflight** の3ステップで、どのAIでも同じ品質を再現します。

## Quick Start
1. `templates/one_pager.md` を埋める
2. `prompts/prompt_meeting.txt` を使って会議メモ → JSON化
3. `prompts/prompt_preflight.txt` で提出前チェック
4. 例: `examples/*.example.json` を `schemas/*.schema.json` で検証

## Validate (AJV CLI)
```bash
npm i -D ajv ajv-cli
npx ajv validate -s schemas/ce.brief.v1.schema.json -d examples/brief.example.json
```
## Validate (Python jsonschema)
```bash
python3 -m venv .venv && . .venv/bin/activate
pip install jsonschema
python docs/validate_json.py schemas/ce.brief.v1.schema.json examples/brief.example.json
```
