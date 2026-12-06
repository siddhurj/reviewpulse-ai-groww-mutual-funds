# Live action evidence — 6 December 2026

The assignment's external write actions were completed separately from the Streamlit demo, after the user explicitly approved both actions.

## 1. Notes/Doc append
- Destination: private Notion project page, **NextLeap Milestone 5 — ReviewPulse AI**.
- URL: https://app.notion.com/p/42ebef2100b181aeb8dae7769fdb83fc
- Action: appended a dated record containing `date`, `top_themes`, `weekly_pulse`, `identified_fee_issue`, `explanation_bullets` and `source_links`.
- Verification: fetched the page after writing and confirmed the appended pulse, six explainer bullets, two official links and structured JSON record were present.

## 2. Gmail draft
- Subject: `Weekly Product Pulse + Customer Clarification —`
- Action: created a Gmail draft containing the weekly pulse and customer fee explainer.
- Verification: retrieved the draft after creation; subject and body were present and the message remained labelled as a draft.
- Sending: **not sent**.

## 3. Important implementation boundary
These external actions were executed by the connected assistant tools after a separate explicit approval. The public Streamlit app does not call Notion or Gmail. Its in-app approval gate creates local JSON and text files only. This distinction is intentional and must be stated during the demo; do not claim that the deployed app is already integrated with live MCP endpoints.

## 4. Evidence location
Use the private Notion project page above and the Gmail draft in the authenticated mailbox for screenshots. Do not expose mailbox identifiers or private draft URLs in the public GitHub repository.
