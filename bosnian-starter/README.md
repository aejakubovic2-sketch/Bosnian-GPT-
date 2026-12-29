# Your first Bosnian text dataset

Start in **conversations.csv**. Open it as UTF-8 with comma separators. The 12 example conversations and 5 test prompts are AI-generated drafts. They have no native-speaker review or rights clearance recorded. The source list is a template. No web content has been imported.

## A pilot with 100 examples

1. Ask five Bosnian speakers from different regions or age groups to write 20 original exchanges each. Have each write 8 everyday chats, 4 requests to institutions or businesses, 4 examples of humor or idioms, and 4 tasks involving spelling or missing context. Include follow-ups. Use invented scenarios and get permission for the specific intended uses. Keep consent records privately.
2. Give each scenario a unique group such as bus_ticket_01. Keep translations, paraphrases and exchanges from the same source conversation in one split. Aim for 80 train and 10 dev in conversations.csv, plus 10 fresh prompts in test.csv. These are pilot numbers. Expand after examining where the model struggles.
3. Have another native speaker check meaning, tone, grammar and factual accuracy. Preserve informal prompts and authentic regional variation. Remove real names, private messages, phone numbers and account details. Keep discarded or uncertain rows out of the export. Check near-duplicates manually.
4. Tune on train. Compare versions using dev. Reserve test for a final blind comparison with the base model. Give the model only the test prompt. Have reviewers score naturalness from 1 to 5 and mark whether each response meets its scoring notes. A small pilot helps find problems, but cannot establish native fluency.

## What to enter

- **sources.csv** records each permission or source. Use a unique source_id and a private record reference or URL. Document the license or permission in license_or_permission. Enter permitted_uses as training, evaluation, or both words separated by a space. Set status to cleared only after verification. Review redistribution and commercial rights separately.
- **conversations.csv** takes a unique id, split (train or dev), group, topic, prompt and reply. Add followup and reply2 together if needed. Use origin such as human_written or ai_generated. Enter the matching source_id in source. Keep any AI origin visible even after editing. Start with rights pending and review draft.
- **test.csv** takes a prompt and short grading notes. Include evidence for factual claims. Keep answers and grading notes private from the model.
- In both data files, set rights to cleared only after checking the intended use. Use blocked if permission is denied. After a human review, enter a pseudonymous reviewer code and set review to approved or rejected.

## Export

Run `python3 prepare.py` in this folder with Python 3.9 or newer. No packages are needed. It rewrites export/train.jsonl, export/dev.jsonl and export/test.jsonl on success. The original files export zero rows by design. Use only train.jsonl for fine-tuning. If the command fails, correct the reported error and rerun before using the outputs.

The script checks required fields, IDs, matching first prompts after ignoring case, punctuation and spaces, and groups shared across splits. It checks recorded permissions and approvals. It cannot verify legal permission, privacy, truth, fluency or semantic similarity. Keep the CSVs for provenance.

## Bosnia and Herzegovina knowledge

Separately, use sources.csv to catalogue official documents, including publisher, direct link, jurisdiction, effective date, access date and reuse terms. A candidate link is included for manual verification. For retrieval, store each permitted passage with its source_id, page or section and relevant dates. Refresh outdated passages. Do not mix these documents into chat training automatically.
