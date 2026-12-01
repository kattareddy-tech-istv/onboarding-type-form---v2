# Cast Onboarding Typeform V2: build files (`T2`)

These files change the live cast onboarding form `Fs6tcBfy` from V1 to the locked V2 (`DEC-14`). Sri made them. The specification is the [locked Typeform V2 document](https://docs.google.com/document/d/195f8fJMwn2KfRcWVLi8X8Hjc7XJMJtulq5GokhXdMPQ/edit?tab=t.dx452vxw247), tabs 0 thru 3.

## Status on December 2, 2026

- **The live form is not changed.** It is V1 plus the November 25 reel question.
- The V2 definition is built and checked. The live form was read again on December 2. Its fields and logic are the same as on November 30.
- A preview form is published: <https://form.typeform.com/to/VSLSeSR9>. It is in the personal Typeform account of Sri, not in the ISTV workspace.
- The live update needs a person with edit access to the ISTV Typeform workspace. Sri does not have this access.

## Files

| File | Use |
|---|---|
| `v2_live_update.json` | The full V2 definition for the live form. It keeps the `id` and `ref` of each V1 field. |
| `v2_draft_create.json` | The same form without field IDs. It makes a new draft copy. |
| `v2_change_report.txt` | The list of changes and the check results. |
| `build_v2.py` | Makes the three files above from a copy of the live form. |
| `RUNBOOK.md` | The steps to make a draft and to change the live form. |
| `live_form_2026-12-02.json` | The live form definition that the build used. |

## What changes

V1 has 34 fields. V2 has 43 fields. 25 fields are identical, 8 are changed, 10 are added, and 1 is removed.

- **Added:** `S1` thru `S8`, a short section introduction, and an optional YouTube link.
- **Changed:** Company Name is required. The five social links are optional. The visual style question (`Q27`) has six styles, a selection of one or two, and is required.
- **Removed:** the November 25 reel question (`social_reel_interview_direction`). `S4` replaces it.
- **Not changed:** the documentary, headshot, press release, bio, landing page and booking fields, and the headshot jump logic.

## The preview form is different from the live update in four items

1. It does not have the ISTV theme.
2. It does not have the headshot upload. The personal Typeform plan does not permit file upload. A text block is in its place.
3. It does not have the headshot jump logic.
4. It has one simple end screen.

The live update file keeps all four items as they are in V1.

## Open items before the live update

- Approval of Tyler in the sync thread.
- Export of the V1 responses. The removal of the old reel question also removes its answers.
- The PDF and Monday steps that run after a submission. It is not known if they get the nine new fields automatically.
- Requests after the lock that are not in these files: an "Other" option (Saqlain), and more questions (Tyler).

## Make the files again

```bash
curl -s https://api.typeform.com/forms/Fs6tcBfy -o live.json
python3 -I build_v2.py live.json .
```

The script stops if the live form does not agree with the V1 structure that it expects.
