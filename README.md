# ✦ Dia Enterprise Operations: AI Triage Engine

## Brief Summary
The **Dia AI Triage Engine** is a prototype of a "Zero-Ticket" support architecture designed to replace traditional, high-friction IT support portals. It features a minimalist, natural-language ingestion UI for the end-user, powered by an LLM backend that dynamically routes, categorizes, and resolves issues. The system simultaneously populates a real-time Pandas-driven operations dashboard, translating chaotic user complaints into structured business intelligence.

---

## 📸 Visual Showcase

*(Note: Replace these placeholder links with the actual screenshots you took of the app)*

**The User Experience (Frictionless Ingestion)** ![User Ingestion UI](assets/user-ui.png)  
*Users submit raw, unstructured text in any language. The AI acts as the Level 1 Support Engineer.*

**The Ops Command Center (Real-Time Analytics)** ![Ops Dashboard](assets/ops-dashboard.png)  
*Raw JSON payloads are instantly aggregated into actionable metrics for the Business Operations team.*

---

## 🎯 Strategic Rationale & Business Impact

Traditional SaaS support models fail to scale linearly. Forcing users to self-diagnose via drop-down menus leads to miscategorized tickets, increased Time-to-Resolution (TTR), and bloated Level 1 support costs. 

This architecture flips the model: **The user provides the friction; the AI provides the structure.**

### Target Operational KPIs
* **Deflection Rate:** Aiming to resolve known Severity 1 & 2 issues instantly via the AI Knowledge Base without human intervention.
* **Cost Per Ticket:** Drastically reducing the volume of Level 1 manual triage, allowing human engineers to focus exclusively on Severity 4/5 escalations.
* **Time-to-Resolution (TTR):** Compressing initial triage and routing from hours to milliseconds.

---

## 🗂 The Data Taxonomy (Ontology)

To ensure the analytics dashboard remains actionable, the AI is constrained by a strict, Mutually Exclusive and Collectively Exhaustive (MECE) categorization rubric and an enterprise ITIL-aligned severity scale.

**Intent Categories:**
* `Authentication` (Guard, SSO, Okta)
* `Integrations` (Jira, Confluence, Figma MCP)
* `Security_and_Policy` (DLP flags, Zero-Trust rules)
* `Performance_and_Stability` (Memory bloat, local LLM lag)
* `AI_and_Skills` (Manifest rejections, hallucinated outputs)
* `Billing_and_Account` (Pro tier, Stripe)
* `UI_UX` (Interface glitches)

**Severity Matrix:**
* **Level 1 (Cosmetic):** Minor UI glitch. No workflow impairment.
* **Level 2 (Minor):** Non-core feature impaired. Easy workaround exists.
* **Level 3 (Moderate):** Core feature impaired. Tedious workaround required.
* **Level 4 (High):** Core workflow blocked. No workaround.
* **Level 5 (Critical):** Total system failure, data loss, or security lockout.

---

## ⚙️ Core Workflows

1. **Ingestion:** The user submits a localized, unstructured complaint (e.g., "My new tab button stopped working", "Mon Atlassian Guard tourne en boucle").
2. **Evaluation:** The LLM cross-references the complaint against a predefined Knowledge Base of known enterprise issues.
3. **Execution:** * *Match Found:* The AI deflects the ticket, providing an immediate, localized resolution.
    * *Unknown/High Severity:* The AI flags it for escalation and generates a 1-sentence technical brief.
4. **Structuring:** The LLM outputs a strict JSON payload containing the intent, severity, language, and resolution status.
5. **Analytics:** The Streamlit backend appends the JSON to a session-state Pandas DataFrame, instantly recalculating the Operations Dashboard.

---

## 🛠 Architecture & Tech Stack

* **Frontend & Dashboard:** `Streamlit` (Chosen for rapid internal tooling and native interactive charting).
* **AI Engine:** `Google Gemini 2.5 Flash` (Chosen for extreme low-latency inference and native strict-JSON `response_mime_type` capabilities).
* **Data Manipulation:** `Pandas` (For dynamic dataframe aggregation and metric calculations).
* **Environment Management:** `python-dotenv` & Streamlit Native Secrets.

---

## 🚀 Local Installation & Setup

Follow these steps to get the Dia Triage Engine running locally on your machine.

### Prerequisites
* Python 3.9 or higher installed.
* A valid [Google Gemini API Key](https://aistudio.google.com/app/apikey).
* Git installed on your local machine.

---

### Step 1: Clone the Repository
Download the project files to your local machine and navigate into the folder.
```bash
git clone [https://github.com/yourusername/dia-triage-engine.git](https://github.com/yourusername/dia-triage-engine.git)
cd dia-triage-engine
```

### Step 2: Create a Virtual Environment
It is highly recommended to use a virtual environment to prevent dependency conflicts with other Python projects on your computer.

**For Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**For Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
With your virtual environment activated, install the required packages (Streamlit, Pandas, and the Google Generative AI SDK).
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
The application requires your API key to function. We use Streamlit's native secrets manager for secure local development.

1. In the root directory of the project, create a hidden folder named `.streamlit`.
2. Inside that folder, create a file named `secrets.toml`.
3. Add your Gemini API key using the following format:

```toml
GEMINI_API_KEY = "your_actual_api_key_here"
```
*(Note: Do not wrap the word export around this variable, and ensure `.streamlit/` is added to your `.gitignore` file).*

### Step 5: Launch the Application
Start the local Streamlit server. This will automatically open the triage dashboard in your default web browser.
```bash
streamlit run app.py
```

---

### Troubleshooting
* **ModuleNotFoundError:** Ensure your virtual environment is activated (you should see `(venv)` in your terminal prompt) before running the installation command.
* **API Key Errors:** Double-check that your `secrets.toml` file is inside the `.streamlit` folder, not the main root directory.

---

### ⚡ Pro-Move: The 1-Click Setup Script
If you prefer to automate the environment setup, you can create a file named `setup.sh` in your root folder and paste the following code. Then, simply run `bash setup.sh` in your terminal to build the environment automatically!

```bash
#!/bin/bash
echo "✦ Initializing Dia Triage Environment..."

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements
echo "✦ Installing dependencies..."
pip install -r requirements.txt

# Create the secrets folder structure
mkdir -p .streamlit
touch .streamlit/secrets.toml

echo "✅ Setup complete! Please add your GEMINI_API_KEY to .streamlit/secrets.toml"
echo "Launch the app by running: streamlit run app.py"
```