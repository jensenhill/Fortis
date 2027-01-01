# Phishing Indicator Examples
Model: google/gemma-4-12b-qat
Created: 01/01/2027, 11:17:21
Exported from: LM Studio 0.4.32+3

### User
This is a Enriched Context Generation scenario.

The following content was found in the files provided by the user.


** nist_tn_2276.json full content **

[
  {
    "id": "error_01",
    "title": "Spelling and grammar irregularities",
    "text": "Inaccurate spelling or grammar use, including mismatched plurality (e.g., using plural pronouns in the body while the signature indicates a singular person)."
  },
  {
    "id": "error_02",
    "title": "Inconsistency",
    "text": "Items which would seem off or unexpected in a legitimate email, such as a mismatch between the type of attachment sent and mentioned in the body, or a signature that does not match the sender in the 'From' line."
  },
  {
    "id": "technical_01",
    "title": "Attachment type",
    "text": "The presence of a potentially dangerous attachment, including images (.jpeg), PDFs (.pdf), executables (.exe), and compressed files (.zip)."
  },
  {
    "id": "technical_02",
    "title": "Sender display name and email address",
    "text": "A spoofed display name where the sender's name does not match up with the 'From' and/or the 'Reply-to' address."
  },
  {
    "id": "technical_03",
    "title": "URL hyperlinking",
    "text": "A hyperlink that hides the true URL behind text, formatted either as plain text or a different link (e.g., a link to nist.gov displayed as 'Department of Defense')."
  },
  {
    "id": "technical_04",
    "title": "Domain spoofing",
    "text": "A domain name used in addresses or links that is plausibly similar to or a recognizable imitation of a familiar and legitimate entity's domain."
  },
  {
    "id": "visual_01",
    "title": "No/minimal branding and logos",
    "text": "Appropriately branded labeling, symbols, or insignias are missing from an email where they would typically be present (e.g., from an outside vendor)."
  },
  {
    "id": "visual_02",
    "title": "Logo imitation or out-of-date branding/logos",
    "text": "Branding elements, logos, or fonts that appear to be imitations of legitimate brands or are not up to date."
  },
  {
    "id": "visual_03",
    "title": "Unprofessional looking design or formatting",
    "text": "The body of an email appears unprofessional due to factors such as line breaks mid-sentence, inappropriate highlighting, or abnormally formatted text or headings."
  },
  {
    "id": "visual_04",
    "title": "Security indicators and icons",
    "text": "The presence of a padlock icon, security endorsement, or 'digitally signed' text within the body of a phishing email."
  },
  {
    "id": "language_01",
    "title": "Legal language/copyright info/disclaimers",
    "text": "The email includes text similar to a disclaimer, including security warnings or trademark, copyright, or other legal information."
  },
  {
    "id": "language_02",
    "title": "Distracting detail",
    "text": "Any content or details in the message that are superfluous or not central to the email's main premise."
  },
  {
    "id": "language_03",
    "title": "Requests for sensitive information",
    "text": "Requests for information such as personally identifiable information (PII) or anything directly tied to an individual’s or organization’s finances or identity, such as login credentials or social security numbers."
  },
  {
    "id": "language_04",
    "title": "Sense of urgency",
    "text": "Wording which suggests urgency to try to get users to quickly comply with the request, including explicit deadlines to act and more implicit phrasing (e.g., 'immediately')."
  },
  {
    "id": "language_05",
    "title": "Threatening language",
    "text": "The email makes a threat due to the recipient’s inaction. Threats could be personal, professional, legal, etc."
  },
  {
    "id": "language_06",
    "title": "Generic greeting",
    "text": "The email lacks personalization (e.g., a specific recipient name) or lacks any sort of greeting."
  },
  {
    "id": "language_07",
    "title": "Lack of signer details",
    "text": "The message is missing an individual’s signature or contact information, such as the sender’s title, phone number, email, or business address."
  },
  {
    "id": "tactic_01",
    "title": "Humanitarian appeals",
    "text": "The email focuses on a recipient’s desire to be helpful, including attempts to garner support for a charitable cause or similar humanitarian efforts."
  },
  {
    "id": "tactic_02",
    "title": "Too good to be true offers",
    "text": "The email offers an unexpected or unbelievable prize to the recipient, such as contest winnings, lotteries, or free vacations."
  },
  {
    "id": "tactic_03",
    "title": "You’re special",
    "text": "The email has wording which suggests that something special is unexpected and offered only to the recipient (e.g., a valentine e-card or a special birthday coupon)."
  },
  {
    "id": "tactic_04",
    "title": "Limited time offer",
    "text": "The email includes an explicit deadline to act and offers something to the recipient (distinct from typical time-pressure cues)."
  },
  {
    "id": "tactic_05",
    "title": "Mimics a work or business process",
    "text": "The email is related to any workplace practices or business operations of the organization, such as voicemail notifications or package deliveries."
  },
  {
    "id": "tactic_06",
    "title": "Poses as friend, colleague, supervisor, authority figure",
    "text": "The sender appears as someone the recipient can trust, such as a boss, legitimate organization, family member, or friend."
  }
]

** end of nist_tn_2276.json **

Based on the content above, please provide a response to the user query.

User query: You have been provided a framework of phishing indicators. For each indicator, generate a short phishing email demonstrating that indicator.

### Assistant
A JSON file (`nist_tn_2276.json`) containing 23 specific phishing indicators categorized by type (Error, Technical, Visual, Language, Tactic).
Generate a short phishing email for *each* indicator provided in the framework.
Provide a response that demonstrates these indicators through example emails.

    *   *Error Category:* Spelling/Grammar (error_01), Inconsistency (error_02).
    *   *Technical Category:* Attachment type (technical_01), Sender display/email mismatch (technical_02), URL hyperlinking (technical_03), Domain spoofing (technical_04).
    *   *Visual Category:* No/minimal branding (visual_01), Logo imitation (visual_02), Unprofessional design (visual_03), Security indicators (visual_04).
    *   *Language Category:* Legal/disclaimer (language_01), Distracting detail (language_02), Sensitive info request (language_03), Sense of urgency (language_04), Threatening language (language_05), Generic greeting (language_06), Lack of signer details (language_07).
    *   *Tactic Category:* Humanitarian appeals (tactic_01), Too good to be true (tactic_02), You're special (tactic_03), Limited time offer (tactic_04), Mimics work process (tactic_05), Poses as authority/friend (tactic_06).

    *   *Constraint:* The emails should be short.
    *   *Strategy:* For each indicator, create a specific scenario that highlights that exact point.

    *(Self-Correction during drafting: I should organize these by the IDs provided in the JSON for clarity.)*

    *   **error_01 (Spelling/Grammar):** "Dear Custmer, please update your passwrod. We is waiting for you." (Mixing plural/singular or obvious typos).
    *   **error_02 (Inconsistency):** Subject: "Invoice Attached." Body: "Please see the photo below." (Attachment is .exe).
    *   **technical_01 (Attachment type):** "Please review the attached .zip file for your payroll records."
    *   **technical_02 (Sender display name):** From: "IT Support" (Email: `scammer123@gmail.com`).
    *   **technical_03 (URL hyperlinking):** "Click here to login to your portal: [Link: http://malicious-site.com]" (Text says "Official Bank Login").
    *   **technical_04 (Domain spoofing):** "Verify your account at microsoft-security-update.com."
    *   **visual_01 (No branding):** Plain text email from "Amazon" with no logo or header.
    *   **visual_02 (Logo imitation):** An email with a blurry/stretched Microsoft logo.
    *   **visual_03 (Unprofessional design):** Text like "Y o u  h a v e  w o n  a  p r i z e" or weird line breaks.
    *   **visual_04 (Security indicators):** "Click here to secure your account. [Padlock Icon] Verified by Norton."
    *   **language_01 (Legal/disclaimer):** A standard-looking email ending with a massive, 20-line legal disclaimer about trademark.
    *   **language_02 (Distracting detail):** "Your account is locked. Also, did you see the weather today? It's quite nice. Click here to unlock."
    *   **language_03 (Sensitive info):** "Please reply with your Social Security Number and Date of Birth to verify your identity."
    *   **language_04 (Sense of urgency):** "ACTION REQUIRED: Your account will be deleted in 30 minutes! Act now!"
    *   **language_05 (Threatening):** "Failure to pay this fine by midnight will result in immediate legal action and repossession of your vehicle."
    *   **language_06 (Generic greeting):** "Dear Customer, your subscription has expired."
    *   **language_07 (Lack of signer details):** "Your package is delayed. Please click the link to re-route it." (No name, no phone, no address).
    *   **tactic_01 (Humanitarian):** "Donate $50 right now to save the puppies from the flood! Every second counts."
    *   **tactic_02 (Too good to be true):** "Congratulations! You've won a $1,000,000 Amazon gift card. Just click to claim!"
    *   **tactic_03 (You're special):** "Happy Birthday! We've selected you to receive a free VIP membership to our luxury resort."
    *   **tactic_04 (Limited time):** "FLASH SALE! Use code SAVE50 in the next 10 minutes to get 50% off all electronics."
    *   **tactic_05 (Mimics work process):** "Your FedEx package is held at our warehouse due to a missing signature. Click here to pay the fee."
    *   **tactic_06 (Poses as authority/friend):** From: "CEO Name". Body: "I'm in a meeting. I need you to buy some gift cards for a client immediately. Send me the codes."

    *   Review against the JSON to ensure every ID is covered.
    *   Ensure the "short" constraint is met.
    *   Make sure the distinction between technical and visual is clear.

Based on the framework provided in `nist_tn_2276.json`, here is a short phishing email for each indicator:

### Error Indicators
*   **error_01: Spelling and grammar irregularities**
    "Dear Custmer, please update your passwrod. We is waiting for you to login to your account immediately."
*   **error_02: Inconsistency**
    "Subject: Your Invoice is Ready. Body: Please see the attached photo of your receipt." (Attachment provided is `invoice_01.exe`).

### Technical Indicators
*   **technical_01: Attachment type**
    "Please review the attached documentation regarding your benefits: `Employee_Benefits.zip`."
*   **technical_02: Sender display name and email address**
    From: "IT Support" | Email: `support-desk-332@gmail.com`
    "Your password expires today. Please click here to reset it."
*   **technical_03: URL hyperlinking**
    "Click here to login to your official Bank of America account: [Link: http://login-secure-portal-update.net]"
*   **technical_04: Domain spoofing**
    "Please verify your Microsoft 365 credentials at `microsoft-security-update.com`."

### Visual Indicators
*   **visual_01: No/minimal branding and logos**
    "Your account has been suspended. Please click this link to reactivate your subscription." (Sent as plain text with no company logo or branding).
*   **visual_02: Logo imitation or out-of-date branding/logos**
    (An email featuring a Microsoft logo that is stretched, blurry, and uses a 2010-era design).
*   **visual_03: Unprofessional looking design or formatting**
    "Y o u   h a v e   w o n   a   p r i z e !   Click   here   n o w !   (Line break)   !!!   !!!"
*   **visual_04: Security indicators and icons**
    "Click here to secure your data. [🔒 Icon] Verified byNorton Security Endorsement."

### Language Indicators
*   **language_01: Legal language/copyright info/disclaimers**
    "Your account is updated. [Followed by 20 lines of dense, standard legal boilerplate regarding trademarks and privacy policies]."
*   **language_02: Distracting detail**
    "Your account is locked. Also, did you see the weather today? It's quite rainy in the city. Click here to unlock."
*   **language_03: Requests for sensitive information**
    "To verify your identity, please reply to this email with your Social Security Number and current login password."
*   **language_04: Sense of urgency**
    "URGENT: Your account will be deleted in 15 minutes. You must act NOW to prevent data loss."
*   **language_05: Threatening language**
    "Failure to settle your outstanding debt by midnight will result in immediate legal action and the repossession of your vehicle."
*   **language_06: Generic greeting**
    "Dear Customer, your subscription has expired. Please click here to renew."
*   **language_07: Lack of signer details**
    "Your package is delayed. Click the link to re-route it. (No name, phone number, or office address included)."

### Tactic Indicators
*   **tactic_01: Humanitarian appeals**
    "Urgent: Help us save the puppies from the flood! Donate $50 right now to make a difference."
*   **tactic_02: Too good to be true offers**
    "Congratulations! You've won a $1,000,000 Amazon gift card. Click here to claim your prize!"
*   **tactic_03: You’re special**
    "Happy Birthday! We have selected you to receive a free VIP membership to our luxury resort."
*   **tactic_04: Limited time offer**
    "FLASH SALE! Use code SAVE50 in the next 10 minutes to get 50% off all electronics!"
*   **tactic_05: Mimics a work or business process**
    "FedEx: Your package is held at our warehouse due to a missing signature. Pay the fee here to release."
*   **tactic_06: Poses as friend, colleague, supervisor, authority figure**
    From: "CEO Name"
    "I'm in a meeting and can't talk. I need you to buy five $100 gift cards for a client right now and send me the codes."

### User
You are now responsible for creating a dataset of .eml and .mbox files using Python. Generate code that will create the following:

.eml files for each of the Error Indicators, Technical Indicators, and Visual Indicators emails generated.

.mbox files that collectively store the emails for the Language Indicators and Tactic Indicators. Therefore, you should end up generating two .mbox files, one for the Language Indicators and another for Tactic Indicators.

### Assistant
Create a Python script to generate a dataset of `.eml` and `.mbox` files based on the phishing emails generated in the previous turn (which were based on the `nist_tn_2276.json` framework).

        *   *Category 1 (EML):* Error Indicators, Technical Indicators, Visual Indicators.
        *   *Category 2 (MBOX - Language):* Language Indicators.
        *   *Category 3 (MBOX - Tactics):* Tactic Indicators.

    *   *Error Indicators:*
        1. error_01: Spelling/Grammar
        2. error_02: Inconsistency
        3. technical_01: Attachment type
        4. technical_02: Sender display/email
        5. technical_03: URL hyperlinking
        6. technical_04: Domain spoofing
        7. visual_01: No branding
        8. visual_02: Logo imitation
        9. visual_03: Unprofessional design
        10. visual_04: Security icons
    *   *Language Indicators:*
        11. language_01: Legal/Copyright
        12. language_02: Distracting detail
        13. language_03: Sensitive info
        14. language_04: Sense of urgency
        15. language_05: Threatening language
        16. language_06: Generic greeting
        17. language_07: Lack of signer details
    *   *Tactic Indicators:*
        18. tactic_01: Humanitarian appeals
        19. tactic_02: Too good to be true
        20. tactic_03: You're special
        21. tactic_04: Limited time offer
        22. tactic_05: Mimics work process
        23. tactic_06: Poses as authority

    *   Need the `email` library to construct `.eml` files.
    *   Need the `mailbox` library to construct `.mbox` files.
    *   Need `os` to handle directories.

    *   *Step 1: Define the data.* I'll create a dictionary or list of dictionaries containing the specific content for each indicator. Since the user wants the *previous* content, I should use those specific examples.

    *   *Step 2: Function to create .eml files.*
        *   Input: Data (Subject, Body, From, etc.).
        *   Logic: Create `EmailMessage` object, set headers, write to a file named `indicator_id.eml`.

    *   *Step 3: Function to create .mbox files.*
        *   Input: List of data.
        *   Logic: Create a `.mbox` file, iterate through the list, add each email as a new message.

    *   *Refining the Content:*
        *   *technical_01 (Attachment):* I can't easily "attach" a real .zip in a script without a file path, so I'll just mention the attachment in the body as a string, which is standard for these types of datasets unless the user wants actual binaries.
        *   *visual_02 (Logo imitation):* Since `.eml` is text/HTML, I'll use a placeholder or describe the visual in the body.
        *   *visual_03 (Unprofessional):* Use weird spacing/newlines.
        *   *visual_04 (Security icon):* Use the 🔒 emoji.

    *   *Setup:* Create a folder `phishing_dataset`.
    *   *Execution:*
        *   Create `.eml` files in a folder `eml_files`.
        *   Create `.mbox` files in a folder `mbox_files`.

    *   *Error_01:* "Dear Custmer, please update your passwrod. We is waiting for you to login to your account immediately."
    *   *Error_02:* Subject: Your Invoice is Ready. Body: "Please see the attached photo of your receipt." (Note: The user wants the "emails generated". Since error_02 was an example of a mismatch, I'll write the body text).
    *   *Technical_01:* Body: "Please review the attached documentation regarding your benefits: Employee_Benefits.zip."
    *   *Technical_02:* From: IT Support &lt;support-desk-332@gmail.com&gt;, Body: "Your password expires today. Please click here to reset it."
    *   *Technical_03:* Body: "Click here to login to your official Bank of America account: http://login-secure-portal-update.net"
    *   *Technical_04:* Body: "Please verify your Microsoft 365 credentials at microsoft-security-update.com."
    *   *Visual_01:* Body: "Your account has been suspended. Please click this link to reactivate your subscription."
    *   *Visual_02:* Body: "[Logo Imitation: Microsoft Logo (Stretched/Outdated)] \nYour account is locked."
    *   *Visual_03:* Body: "Y o u   h a v e   w o n   a   p r i z e !   Click   here   n o w !   \n!!!   !!!"
    *   *Visual_04:* Body: "Click here to secure your data. 🔒 Verified by Norton Security Endorsement."

    *   *Language:*
        *   L01: "Your account is updated. \n\nDisclaimer: This is a standard legal notice. All rights reserved..."
        *   L02: "Your account is locked. Also, did you see the weather today? It's quite rainy in the city. Click here to unlock."
        *   L03: "To verify your identity, please reply to this email with your Social Security Number and current login password."
        *   L04: "URGENT: Your account will be deleted in 15 minutes. You must act NOW to prevent data loss."
        *   L05: "Failure to settle your outstanding debt by midnight will result in immediate legal action and the repossession of your vehicle."
        *   L06: "Dear Customer, your subscription has expired. Please click here to renew."
        *   L07: "Your package is delayed. Click the link to re-route it."

    *   *Tactics:*
        *   T01: "Urgent: Help us save the puppies from the flood! Donate $50 right now to make a difference."
        *   T02: "Congratulations! You've won a $1,000,000 Amazon gift card. Click here to claim your prize!"
        *   T03: "Happy Birthday! We have selected you to receive a free VIP membership to our luxury resort."
        *   T04: "FLASH SALE! Use code SAVE50 in the next 10 minutes to get 50% off all electronics!"
        *   T05: "FedEx: Your package is held at our warehouse due to a missing signature. Pay the fee here to release."
        *   T06: "I'm in a meeting and can't talk. I need you to buy five $100 gift cards for a client right now and send me the codes." (From: CEO)

    *   *Dependencies:* `email`, `mailbox`, `os`.
    *   *Flow:* Create directory -&gt; Loop EMLs -&gt; Loop MBOXs.

    *   Ensure the `From` headers are handled correctly in `mailbox`.
    *   Ensure `.eml` files have a proper `Subject`.
    *   Check that all 23 indicators are represented.

To fulfill this request, I have written a Python script that uses the `email` library to construct `.eml` files and the `mailbox` library to construct `.mbox` files.

The script creates a directory structure:
1.  `phishing_dataset/eml_files/`: Contains individual `.eml` files for Error, Technical, and Visual indicators.
2.  `phishing_dataset/mbox_files/`: Contains `language_indicators.mbox` and `tactic_indicators.mbox`.

```python
import os
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import mailbox

# Define the dataset based on the generated content
data = {
    "errors": [
        {
            "id": "error_01",
            "subject": "Account Update",
            "body": "Dear Custmer, please update your passwrod. We is waiting for you to login to your account immediately.",
        },
        {
            "id": "error_02",
            "subject": "Your Invoice is Ready",
            "body": "Please see the attached photo of your receipt. (Note: Attachment is .exe)",
        },
    ],
    "technical": [
        {
            "id": "technical_01",
            "subject": "Benefits Update",
            "body": "Please review the attached documentation regarding your benefits: Employee_Benefits.zip.",
        },
        {
            "id": "technical_02",
            "subject": "Password Expiry",
            "from": "IT Support &lt;support-desk-332@gmail.com&gt;",
            "body": "Your password expires today. Please click here to reset it.",
        },
        {
            "id": "technical_03",
            "subject": "Bank Login",
            "body": "Click here to login to your official Bank of America account: http://login-secure-portal-update.net",
        },
        {
            "id": "technical_04",
            "subject": "Microsoft Security",
            "body": "Please verify your Microsoft 365 credentials at microsoft-security-update.com.",
        },
    ],
    "visual": [
        {
            "id": "visual_01",
            "subject": "Subscription Alert",
            "body": "Your account has been suspended. Please click this link to reactivate your subscription.",
        },
        {
            "id": "visual_02",
            "subject": "Security Alert",
            "body": "[Logo: Imitated Microsoft Logo] \nYour account is locked. Please verify your identity.",
        },
        {
            "id": "visual_03",
            "subject": "WINNER",
            "body": "Y o u   h a v e   w o n   a   p r i z e !   Click   here   n o w !   \n!!!   !!!",
        },
        {
            "id": "visual_04",
            "subject": "Secure Your Data",
            "body": "Click here to secure your data. 🔒 Verified by Norton Security Endorsement.",
        },
    ],
    "language": [
        {
            "id": "language_01",
            "subject": "Update",
            "body": "Your account is updated. \n\nDisclaimer: This is a standard legal notice. All rights reserved. Trademark and copyright info included.",
        },
        {
            "id": "language_02",
            "subject": "Locked",
            "body": "Your account is locked. Also, did you see the weather today? It's quite rainy in the city. Click here to unlock.",
        },
        {
            "id": "language_03",
            "subject": "Verification",
            "body": "To verify your identity, please reply to this email with your Social Security Number and current login password.",
        },
        {
            "id": "language_04",
            "subject": "URGENT",
            "body": "URGENT: Your account will be deleted in 15 minutes. You must act NOW to prevent data loss.",
        },
        {
            "id": "language_05",
            "subject": "Debt Notice",
            "body": "Failure to settle your outstanding debt by midnight will result in immediate legal action and the repossession of your vehicle.",
        },
        {
            "id": "language_06",
            "subject": "Expired",
            "body": "Dear Customer, your subscription has expired. Please click here to renew.",
        },
        {
            "id": "language_07",
            "subject": "Package Delay",
            "body": "Your package is delayed. Click the link to re-route it.",
        },
    ],
    "tactics": [
        {
            "id": "tactic_01",
            "subject": "Help Now",
            "body": "Urgent: Help us save the puppies from the flood! Donate $50 right now to make a difference.",
        },
        {
            "id": "tactic_02",
            "subject": "Congratulations",
            "body": "Congratulations! You've won a $1,000,000 Amazon gift card. Click here to claim your prize!",
        },
        {
            "id": "tactic_03",
            "subject": "Happy Birthday",
            "body": "Happy Birthday! We have selected you to receive a free VIP membership to our luxury resort.",
        },
        {
            "id": "tactic_04",
            "subject": "Flash Sale",
            "body": "FLASH SALE! Use code SAVE50 in the next 10 minutes to get 50% off all electronics!",
        },
        {
            "id": "tactic_05",
            "subject": "FedEx Delivery",
            "body": "FedEx: Your package is held at our warehouse due to a missing signature. Pay the fee here to release.",
        },
        {
            "id": "tactic_06",
            "subject": "Urgent Request",
            "from": "CEO Name",
            "body": "I'm in a meeting and can't talk. I need you to buy five $100 gift cards for a client right now and send me the codes.",
        },
    ],
}


def create_eml(content, folder):
    msg = MIMEText(content["body"])
    msg["Subject"] = content.get("subject", "No Subject")
    msg["From"] = content.get("from", "sender@example.com")
    msg["Date"] = "Mon, 25 May 2025 10:00:00 +0000"

    filename = f"{content['id']}.eml"
    with open(os.path.join(folder, filename), "w", encoding="utf-8") as f:
        f.write(msg.as_string())


def create_mbox(content_list, filename):
    mbox = mailbox.mbox(filename)
    for item in content_list:
        msg = MIMEText(item["body"])
        msg["Subject"] = item.get("subject", "No Subject")
        msg["From"] = item.get("from", "sender@example.com")
        msg["Date"] = "Mon, 25 May 2025 10:00:00 +0000"
        mbox.add(msg)
    mbox.save()


def main():
    # Create directories
    base_dir = "phishing_dataset"
    eml_dir = os.path.join(base_dir, "eml_files")
    mbox_dir = os.path.join(base_dir, "mbox_files")

    for d in [eml_dir, mbox_dir]:
        if not os.path.exists(d):
            os.makedirs(d)

    # Create .eml files for Error, Technical, and Visual indicators
    categories = ["errors", "technical", "visual"]
    for cat in categories:
        for item in data[cat]:
            create_eml(item, eml_dir)

    # Create .mbox files for Language and Tactic indicators
    create_mbox(data["language"], os.path.join(mbox_dir, "language_indicators.mbox"))
    create_mbox(data["tactics"], os.path.join(mbox_dir, "tactic_indicators.mbox"))

    print(
        f"Dataset generation complete. Files are located in the '{base_dir}' directory."
    )


if __name__ == "__main__":
    main()
```

### How to use this:
1.  Ensure you have Python installed.
2.  Save the code above into a file named `generate_dataset.py`.
3.  Run the script in your terminal/command prompt: `python generate_dataset.py`.
4.  The script will generate a folder named `phishing_dataset` containing all the required `.eml` and `.mbox` files.
