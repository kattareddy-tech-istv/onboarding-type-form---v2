# Cast Onboarding Typeform V2: build runbook

Source: live form `Fs6tcBfy`, read again on December 2, 2026 (same fields and logic as on November 30). Specification: locked Typeform V2 document, tabs 0 thru 3.

## Files

| File | Use |
|---|---|
| `v2_draft_create.json` | Makes a new draft form. It does not change the live form. |
| `v2_live_update.json` | Changes the live form. Use it only after Tyler approves the draft. |
| `v2_change_report.txt` | The list of changes and the check results. |
| `build_v2.py` | Makes the two JSON files again from a new copy of the live form. |

## Step 1: make the draft form

You need a Typeform personal access token with the scopes `forms:read` and `forms:write`.

```bash
export TYPEFORM_TOKEN="put-the-token-here"

curl -X POST https://api.typeform.com/forms \
  -H "Authorization: Bearer $TYPEFORM_TOKEN" \
  -H "Content-Type: application/json" \
  --data @v2_draft_create.json
```

The answer contains `_links.display`. This is the preview link of the draft.

## Step 2: check the draft

1. Open the preview link.
2. Make sure that S1 is after Date of Birth and before Social Media Links.
3. Make sure that the seven social questions are after the Episode Takeaways question.
4. Select three styles in S3. The form must stop you. Do the same test for the visual style question.
5. Make sure that the old reel question is not in the form.
6. Upload a headshot. The form must go directly to the press release email question.
7. Complete the form one time.

## Step 3: get approval

1. Send the preview link to Dagim and Saqlain for a check.
2. Send the preview link to Tyler for approval.

## Step 4: change the live form

Do these steps only after the approval.

1. Export all responses of the live form. The removal of the old reel question also removes its answers from the results.
2. Add the nine new fields to Monday and to the Context Packet.
3. Download the live form again and make the files again. A person can change the live form after December 2.

```bash
curl -s https://api.typeform.com/forms/Fs6tcBfy -o live.json
python3 -I build_v2.py live.json .
```

4. Send the update.

```bash
curl -X PUT https://api.typeform.com/forms/Fs6tcBfy \
  -H "Authorization: Bearer $TYPEFORM_TOKEN" \
  -H "Content-Type: application/json" \
  --data @v2_live_update.json
```

5. Complete the live form one time as a test. Make sure that the answers arrive in Monday.
6. Save the new form definition in `sources/native/` of the playbook.

## Cautions

- `PUT` replaces the full form definition. Do not edit `v2_live_update.json` manually. A field with no `id` becomes a new field, and Typeform removes the old field and its answers.
- The two JSON files were not sent to the ISTV workspace. The same fields passed the Typeform validator in a personal account (preview form `VSLSeSR9`). The file upload field and the theme were not tested there. If the API refuses a property, correct that property in `build_v2.py` and make the files again.
- The helper text of Company Name is in the question title. The other fields of that group use the same method.
- "Other" in S1 is the built-in "Other" option of Typeform.
- The Monday and webhook connections of the live form were not examined.
