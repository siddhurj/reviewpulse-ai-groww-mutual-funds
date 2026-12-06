# Workflow and approval design

```mermaid
flowchart TD
 A[Public customer feedback CSV] --> B[Validate columns and dates]
 B --> C[Theme classification: max 5]
 C --> D[Human review of labels and evidence]
 D --> E[Weekly product pulse <= 250 words]
 D --> F[Fee issue and official source check]
 E --> G[Approval preview]
 F --> G
 G --> H{Human approval?}
 H -- No --> I[No external action; edit or stop]
 H -- Yes --> J[Append structured record]
 J --> K[Create Gmail draft; never auto-send]
 J --> L[Append to Docs/Notion]
```

## What is automated vs human-controlled
- Automated in this prototype: CSV validation, keyword-assisted theme suggestions, counts, draft output, structured record generation.
- Human-controlled: final theme labels, whether a quote is relevant, fee explanation accuracy, approval to write records/create a draft.
- External action: the demo writes local files after approval. A connected MCP implementation would call a Notes/Docs append action and Gmail `create_draft` only after approval. No message is sent.
- Limitation: this packaged demo simulates those MCP actions locally; it does not claim to have called Google Docs or Gmail from the Streamlit process.
