# 3-minute demo script

**0:00–0:20 — Introduce the problem**  
“ReviewPulse AI turns public mutual-fund feedback into a weekly product update and a customer-ready clarification, while keeping a human approval step before any action.”

**0:20–0:55 — Show the dataset**  
“Here is the review CSV. Each row has a source URL, date, product scope, exact excerpt, and an evidence/confidence note. We exclude unrelated Groww stock and F&O feedback.”

**0:55–1:25 — Show themes and pulse**  
“The prototype groups feedback into no more than five themes. The three leading themes in this small sample are BER/TER clarity, SIP allocation/update visibility, and beginner education. The weekly pulse is under 250 words.”

**1:25–1:55 — Show customer explainer**  
“The fee explainer is based on Groww's own BER explanation and AMFI's TER disclosure page. It explains why the figures differ without suggesting that a separate bank debit occurred.”

**1:55–2:35 — Demonstrate approval gate**  
“Before approval, no output record is written. I review the evidence and check the approval box. Only then does the prototype create the structured JSON record and email draft text. It never sends an email.”

**2:35–3:00 — Close with limitations**  
“This is a working prototype using a small public sample. The BER/TER confusion is one observed post, not proven recurrence. The next step is to expand the sample and connect real Notes/Docs and Gmail MCP actions behind the same approval gate.”
