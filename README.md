# ReviewPulse AI — Groww Mutual Funds | NextLeap Milestone 5

## Project overview
ReviewPulse AI turns a small sample of public mutual-fund feedback into a structured product update and a factual customer clarification. It includes:
1. A CSV feedback dataset and keyword-assisted theme suggestions (maximum five themes).
2. A weekly product pulse (under 250 words) with three attributed excerpts and three action ideas.
3. A neutral BER/TER explainer (six bullets, two official references and a last-checked date).
4. A human approval gate that creates local JSON and email-draft artefacts.
5. A separately executed and verified live Notion append and Gmail draft for the 6 Dec 2026 run (see `MCP_ACTION_EVIDENCE.md`).

## Product context
The project continues the Milestone 4 product context: Groww Mutual Funds. The sample is broader mutual-fund app experience and does not support scheme-specific conclusions about any individual fund.

## Evidence and limitations
- Ten public posts across ten distinct discussions, dated 10 Oct–30 Nov 2026, within the selected 14 Sep–6 Dec 2026 review window.
- Some posts are category-level, questions rather than complaints, or discuss a reported case; Groww attribution and evidence type are labelled in the CSV.
- BER/TER confusion is represented by one Groww-specific post. Recurrence is **not established**.
- SIP/NAV timing comments and portfolio discrepancies are user reports or allegations, not verified defects. One discussion summarises a reported case and Groww clarification; it is not independent proof.
- Public posts are self-selected and are not verified support tickets or representative customer research. Do not infer prevalence or confirmed product defects.

## Fee issue and official references
The identified issue is a potential comprehension gap between the BER displayed on Groww and the broader TER disclosed elsewhere. One independent Groww-specific post supports treating this as an early signal, not a recurring issue.
- Groww BER explanation: https://groww.in/updates/groww-now-shows-base-expense-ratio-instead-of-total-expense-ratio
- AMFI TER disclosures: https://www.amfiindia.com/ter-of-mf-schemes

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
The app loads `data/groww_mutual_fund_public_feedback.csv` by default. An uploaded CSV must include `review_id,date,source,source_url,product_scope,review_text`; optional fields include `theme`, `rating`, `evidence_type` and `confidence`.

## Approval gate and MCP action boundary
The Streamlit prototype has two explicit checkboxes: review completed and local-file creation approved. Only then does it write `outputs/approval_record.json` and `outputs/gmail_draft_text.txt`. This is a **local simulation** of the action stage; it does not invoke external services from the app.

For the 6 Dec 2026 milestone run, after separate explicit human approval:
- The structured record was appended to the private Notion project document and verified by fetching the page.
- A Gmail draft with subject `Weekly Product Pulse + Customer Clarification —` was created and retrieved for verification. It remains a draft; it was not sent.

Evidence links and implementation boundary are documented in `MCP_ACTION_EVIDENCE.md`. The live Notion/Gmail actions were performed through connected assistant tools, not by the deployed Streamlit process. A production-grade app integration would require authenticated server-side MCP/API credentials, permission handling, audit logging and a confirmation step immediately before each external write.

## Files
- `app.py` — Streamlit prototype and local approval simulation
- `data/groww_mutual_fund_public_feedback.csv` — public feedback sample with scope and evidence notes
- `outputs/weekly_product_pulse.md` — weekly product pulse
- `outputs/fee_explainer.md` — customer-facing fee explainer
- `outputs/approval_record.json` — structured record matching the assignment schema
- `outputs/gmail_draft_text.txt` — draft text preview
- `sources.md` — source URLs and collection notes
- `WORKFLOW.md` — workflow and control boundary
- `MCP_ACTION_EVIDENCE.md` — proof references for separate live Notion/Gmail actions
- `DEMO_SCRIPT.md` — concise demo narration
- `LINKEDIN_POST.md` — LinkedIn post draft
- `SUBMISSION_CHECKLIST.md` — submission status
