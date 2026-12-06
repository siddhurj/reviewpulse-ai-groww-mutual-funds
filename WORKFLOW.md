# Workflow and approval design

```mermaid
flowchart TD
 A[Public feedback CSV] --> B[Validate required fields and dates]
 B --> C[Keyword-assisted theme suggestions]
 C --> D[Human review and correction]
 D --> E[Weekly product pulse <= 250 words]
 D --> F[Fee issue + official source check]
 E --> G[Approval preview]
 F --> G
 G --> H{Explicit human approval?}
 H -- No --> I[Stop; no write]
 H -- Yes --> J[Local demo JSON + draft text]
 H -- Yes, separate connected workflow --> K[Append record to private Notion doc]
 K --> L[Create Gmail draft only]
 L --> M[Human sends separately if desired]
```

## Control boundary
- **Automated in Streamlit:** CSV validation, keyword-assisted theme suggestions, counts, display of prepared pulse/explainer, local artefact creation after approval.
- **Human-controlled:** review of source evidence, correction of themes, wording approval and explicit approval before any action.
- **External action verified for 6 Dec 2026:** a separate connected workflow appended the record to the private Notion project page and created a Gmail draft after explicit approval. Both were re-read/verified. No email was sent.
- **Important limitation:** the deployed Streamlit app does not itself authenticate to or call Notion/Gmail. Its approval button writes local files only. Do not describe the app as a fully integrated MCP client.

## Safety and evidence principles
- Keep the sample size and product attribution visible.
- Do not label BER/TER confusion recurring: only one independent Groww-specific post was found.
- Do not treat user interpretations as confirmed technical defects.
- Never auto-send customer communications.
