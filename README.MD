# Quantitative Cyber Risk Assessment Engine & Compliance Crosswalk

## Project Overview
This project demonstrates a programmatic approach to Governance, Risk, and Compliance (GRC). Instead of managing risk in static spreadsheets, I built a Python-based risk engine that ingests threat scenarios, calculates inherent and residual risk using standard quantitative formulas (Likelihood × Impact), and outputs actionable data visualizations. 

Additionally, all mitigating controls are mapped to the **NIST CSF 2.0** framework to bridge the gap between technical operations and compliance requirements.

## 🛠 Tools & Frameworks Used
* Languages: Python (Pandas, Seaborn, Matplotlib)
* Data Structures: JSON
* Frameworks: NIST Cybersecurity Framework (CSF) 2.0
* Core Concepts: Quantitative Risk Analysis, Threat Modeling, Control Mapping

## 📊 The Automated Risk Engine
The Python script (`scripts/risk_engine.py`) processes raw threat data and automatically categorizes the severity of each risk before and after controls are applied. 

### Residual Risk Distribution
Below is the auto-generated heatmap showing our residual risk posture after mitigating controls are applied:

![Residual Risk Heatmap](outputs/residual_risk_heatmap.png)

## 🛡️ Risk & Compliance Snapshot

| Scenario ID | Threat | Mitigating Control | Residual Risk | NIST CSF 2.0 |
| :--- | :--- | :--- | :---: | :--- |
| **RSK-01** | Public, Unencrypted S3 Bucket | Enable AES-256 & Block Public Access | **Low** | `PR.DS-01` |
| **RSK-02** | Missing MFA on VPN | Enforce FIDO2 / Okta MFA | **Low** | `PR.AA-01` |
| **RSK-03** | Unpatched Domain Controller | Automated Patch Management | **Low** | `ID.RA-01` |

*View the full data in `/data/scenarios.json` and the complete framework mapping in `/docs/nist_crosswalk.md`.*

## ⚙️ How to Run This Project Locally
1. Clone this repository to your local machine.
2. Ensure Python 3.x is installed.
3. Install the required dependencies:
   ```bash
   pip install pandas seaborn matplotlib numpy