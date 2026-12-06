# ReviewPulse AI — Groww Mutual Funds | NextLeap Milestone 5

## Project overview
ReviewPulse AI is a prototype workflow that converts public customer feedback into:
1. A structured feedback dataset and theme analysis (maximum five themes).
2. A weekly product pulse (maximum 250 words).
3. A factual customer-facing explainer for a fee/charge confusion point.
4. An approval-gated structured record and email draft.

## Product context
The project continues the Milestone 4 product context: Groww mutual funds. The earlier chatbot focused on SBI Large Cap, SBI Flexicap, SBI ELSS Tax Saver and SBI Small Cap. This public feedback sample is broader Groww/mutual-fund experience and does **not** support scheme-specific conclusions about those four SBI schemes.

## Evidence and limitations
- Included sample: four public excerpts from three discussions in the recent review window.
- Two excerpts come from one Reddit discussion; they are not independent reviews.
- The sample is small, self-selected and not representative of Groww customers.
- The BER/TER confusion is one clearly documented Groww-specific example in this sample. Recurrence is **not established**.
- Some posts relate to mutual funds generally rather than a verified Groww complaint. Their product scope is labelled in the CSV.
- Do not interpret these findings as verified support tickets, sentiment prevalence, or proof of a platform defect.

## Fee issue
A user questioned why the expense ratio shown on Groww differed from a larger figure found elsewhere. Groww's own explanation says the primary figure displayed on the fund detail page is BER, while TER is broader and includes applicable brokerage, transaction costs and statutory levies. AMFI publishes TER disclosures.

Official sources:
- Groww: https://groww.in/updates/groww-now-shows-base-expense-ratio-instead-of-total-expense-ratio
- AMFI: https://www.amfiindia.com/ter-of-mf-schemes

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
The app loads the included CSV by default. You can upload another CSV with columns:
`review_id,date,source,source_url,product_scope,review_text`
Optional columns include `theme`, `rating`, `evidence_type`, and `confidence`.

## Human approval and MCP design
The app includes two approval checkboxes. No local record or email draft file is created until the user confirms review and explicitly approves. After approval, it writes:
- `outputs/approval_record.json`
- `outputs/gmail_draft_text.txt`

This packaged prototype simulates the MCP actions locally. In a connected production workflow, the same approval checkpoint would precede:
- a Notes/Docs append action, and
- Gmail `create_draft` (not send).

The Streamlit app itself does not call Gmail or Google Docs APIs. The Gmail draft in the app is a local text artefact; create a real Gmail draft only after reviewing and approving its exact contents. No email is ever auto-sent.

## Project files
- `app.py` — Streamlit prototype
- `data/groww_mutual_fund_public_feedback.csv` — feedback data and source metadata
- `outputs/weekly_product_pulse.md` — weekly update
- `outputs/fee_explainer.md` — customer explainer
- `outputs/approval_record.json` — structured record schema/sample
- `outputs/gmail_draft_text.txt` — draft content preview
- `sources.md` — source list and collection notes
- `WORKFLOW.md` — workflow and approval architecture
- `DEMO_SCRIPT.md` — 3-minute demo narration
- `LINKEDIN_POST.md` — LinkedIn post draft
- `SUBMISSION_CHECKLIST.md` — final submission checklist
