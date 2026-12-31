# Phishing Indicator Extraction Prompt
Model: google/gemma-4-12b-qat
Created: 31/12/2026, 07:07:18
Exported from: LM Studio 0.4.32+3

### User
Generate a prompt for an LLM. It will be provided with an email and needs to extract phishing indicators using a provided framework represented in a JSON format. Each indicator needs to be considered in turn, and a list of relevant indicators would need to be returned. I can insert the framework where necessary, leave a placeholder where it should go.

For example, an indicator in the framework is:
{
    "id": "technical_01",
    "title": "Attachment type",
    "text": "The presence of a potentially dangerous attachment, including images (.jpeg), PDFs (.pdf), executables (.exe), and compressed files (.zip)."
  }

### Assistant
Extract phishing indicators from an email.
An email and a JSON framework of indicators.
Return a list of relevant indicators found in the email.
Sequential analysis (consider each indicator in turn) and structured output.
The user will provide the JSON framework in a placeholder.

    *   *Role:* Cybersecurity Analyst / Phishing Triage Specialist.
    *   *Task:* Analyze the provided email against a specific set of indicators.
    *   *Input Data:*
        1.  The Email (Body, Sender, Subject, etc.).
        2.  The Framework (JSON).
    *   *Process:*
        1.  Scan the email.
        2.  Iterate through every item in the JSON framework.
        3.  Check if the indicator's criteria are met.
        4.  If met, include it in the results.
    *   *Output Format:* A structured list (JSON or Markdown) of identified indicators.

    *   *System Prompt:* "You are an expert cybersecurity analyst. Your task is to analyze an email for phishing indicators based on a specific framework."
    *   *Instructions:*
        *   "Look at the email carefully."
        *   "Go through each indicator in the JSON provided."
        *   "If an indicator is present, explain why (provide evidence)."
        *   "If not present, skip it."
    *   *Output Structure:* I should suggest a clean format like a JSON object or a list of objects to make it easy for the user to parse later.

    *   *Option 1: Strict/JSON output (Best for automation).*
    *   *Option 2: Detailed/Explanatory output (Best for human review).*

    *   *Refining Option 1 (The "Analyst" approach):*
        *   Context: "Analyze the email for phishing."
        *   Step-by-step: 1. Read email. 2. Iterate JSON. 3. Map evidence.
        *   Constraints: "Do not invent indicators." "Be precise."

    *   *Framework:* `[INSERT_FRAMEWORK_HERE]`
    *   *Email:* `[INSERT_EMAIL_HERE]`

    *   Include "Chain of Thought" (CoT) to improve accuracy (e.g., "Think step-by-step").
    *   Ensure the LLM understands the difference between "present" and "not present."
    *   Clarify how to handle "False Positives" (maybe optional, but good for quality).

To get the best results from an LLM for this task, you need a prompt that enforces **Chain of Thought (CoT) reasoning**. This ensures the model doesn't "skim" the email but actually evaluates each indicator one by one as you requested.

Here are two versions: **Option 1** is best if you want a clean, structured output (like JSON) for further automation. **Option 2** is best if you want a human-readable report with explanations.

### Option 1: Structured Output (Best for automation)
Use this if you plan to pipe the LLM's response into another tool or a database.

```markdown
### Role
You are an expert Cybersecurity Analyst specializing in email security and phishing detection.

### Task
Analyze the provided email against a specific set of phishing indicators. You must evaluate every single indicator provided in the framework sequentially.

### Framework
[INSERT_FRAMEWORK_HERE]

### Instructions
1. Read the provided Email thoroughly.
2. Iterate through every indicator in the Framework provided above.
3. For each indicator:
   - Determine if it is present in the email.
   - If present, extract the specific evidence from the email.
   - If not present, ignore it in the final output.
4. Provide the final result as a JSON array of objects. Each object should contain the `id`, `title`, and a `reasoning` field explaining the evidence found.

### Constraints
- Do not include indicators that are not present in the email.
- If an indicator is ambiguous, lean towards "Present" if there is any suspicion, but provide a clear explanation in the reasoning.
- Do not hallucinate indicators that are not in the framework.

### Email to Analyze:
[INSERT_EMAIL_HERE]

### Output Format:
```json
[
  {
    "id": "...",
    "title": "...",
    "reasoning": "Detailed explanation of why this was triggered based on the email content."
  }
]
```
```

---

### Option 2: Detailed Analysis (Best for human review)
Use this if you want the LLM to explain *why* it thinks something is a threat in a conversational way.

```markdown
### Role
You are a Phishing Triage Specialist. Your goal is to identify security risks in emails based on a specific provided framework.

### Framework
[INSERT_FRAMEWORK_HERE]

### Task
I will provide you with an email. You are to perform a systematic audit of this email against the framework provided. 

### Process
For every indicator in the framework, perform the following check:
1. **Scan:** Look for evidence of the indicator in the email (Subject, Body, Sender info, Links, or Attachments).
2. **Evaluate:** Decide if the indicator is present.
3. **Document:** If present, list it in your final report with a quote or description of the evidence.

### Reporting Requirements
Provide a summary at the end of your analysis stating the overall "Risk Level" (Low, Medium, High, or Critical) based on the number and severity of the indicators found.

### Email to Analyze:
[INSERT_EMAIL_HERE]

### Response Format:
**Indicator Analysis:**
- **[Indicator Title] ([ID]):** [Explain if present/not present and provide evidence]
- (Repeat for all indicators...)

**Summary:**
- **Risk Level:** [Level]
- **Key Findings:** [Short summary of the most dangerous elements]
```

---

### Tips for best results:

*   **Temperature Setting:** If you are using an API (like OpenAI or Anthropic), set the `temperature` to **0** or **0.1**. This makes the model more deterministic and less likely to "imagine" indicators that aren't there.
*   **Handling Links:** If the email contains URLs, it is helpful to tell the LLM: *"If a URL is present, analyze the domain structure for common phishing tactics (e.g., typosquatting, unusual TLDs)."*
*   **Multi-turn (Optional):** If the email is extremely long, you can ask the LLM to *"First, summarize the email's intent, then perform the indicator analysis"* to help it stay focused.
