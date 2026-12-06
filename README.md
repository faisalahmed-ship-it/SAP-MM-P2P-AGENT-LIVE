# 📦 SAP MM Procure-to-Pay (P2P) AI Agent

An interactive AI-powered SAP Materials Management (MM) and Procure-to-Pay (P2P) assistant built with **Python**, **Streamlit**, **Groq LLM**, and **Plotly**. 

Users can explore enterprise SAP MM datasets, run natural-language queries across the entire P2P lifecycle, perform automated 3-way match audits, and generate interactive bar, pie, and line charts on demand.

https://sap-mm-p2p-agent-live-b4fgz5sdrfuvoynu6jmv8w.streamlit.app/

---

## 🚀 Key Features

* **End-to-End SAP MM P2P Coverage:** Queries across Enterprise Structure, Material Master, Purchasing (`ME21N`/`ME23N`), Goods Receipts (`MIGO`), and Logistics Invoice Verification (`MIRO`).
* **Automated 3-Way Match Audits:** Cross-checks Purchase Orders, Goods Receipts, and Invoices to detect quantity or price variances and pending GR/IR items.
* **Dynamic Data Visualization:** Generates interactive **Bar**, **Pie**, and **Line** charts directly inside the chat interface using Plotly.
* **Live SAP Table Explorer:** Built-in sidebar viewer to inspect raw SAP tables (`org_structure`, `materials`, `purchase_orders`, `goods_receipts`, `invoices`).
* **Multi-Model Support:** Dynamically fetches active Groq LLMs so users can switch models directly from the UI.

---

## 🗂️ Dataset Overview

| File | SAP MM Module / Domain | Key Contents |
| :--- | :--- | :--- |
| `org_structure.csv` | Enterprise Structure | Company Codes, Plants, Storage Locations, Purchasing Orgs |
| `materials.csv` | Material Master | Material IDs, Descriptions, Valuation Classes, Unit Prices, Stock |
| `purchase_orders.csv` | Purchasing (`ME21N`/`ME23N`) | PO Numbers, Vendors, Ordered Quantities, Net Values |
| `goods_receipts.csv` | Inventory Management (`MIGO`) | GR Documents, PO References, Received Quantities, Storage Locations |
| `invoices.csv` | Invoice Verification (`MIRO`) | Invoice Documents, PO References, Billed Amounts, Posting Status |

---

## 💬 Sample Prompts to Try

* **Enterprise Structure:** *"List all Company Codes, Plants, and Storage Locations in our SAP org structure."*
* **3-Way Match Audit:** *"Perform a 3-way match check (PO vs. MIGO vs. MIRO) across all orders and highlight any discrepancies."*
* **MIGO / MIRO Tracking:** *"Which Purchase Orders have completed MIGO Goods Receipt, and which are still awaiting MIRO invoices?"*
* **Inventory Analysis:** *"Show total inventory valuation across all materials and highlight low-stock items."*
* **Interactive Charts:**
  * *"Generate a pie chart showing the percentage share of Purchase Order spend by vendor."*
  * *"Create a bar chart comparing total PO value, MIGO receipt value, and MIRO invoice value."*

---

## 🛠️ Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd SAP-MM-P2P-AGENT-LIVE
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your Groq API key:**
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Launch the app:**
   ```bash
   streamlit run app.py
   ```

---

## 🧰 Tech Stack

* **Frontend & Hosting:** Streamlit / Streamlit Community Cloud
* **LLM Inference:** Groq API
* **Data Processing:** Pandas
* **Visualization:** Plotly Express
*
