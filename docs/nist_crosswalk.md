# NIST CSF 2.0 Control Mapping

This document maps the mitigating technical controls from our quantitative risk scenarios to the National Institute of Standards and Technology (NIST) Cybersecurity Framework (CSF) 2.0.

| Scenario ID | Threat Description | Mitigating Control | NIST CSF 2.0 Subcategory | Subcategory Description |
| :--- | :--- | :--- | :--- | :--- |
| **RSK-01** | Unencrypted AWS S3 bucket containing PII. | Enable AES-256 KMS encryption and enforce Block Public Access. | **PR.DS-01** | The confidentiality, integrity, and availability of data-at-rest are protected. |
| **RSK-02** | Missing MFA on the corporate VPN portal. | Enforce FIDO2 hardware tokens or push-based MFA for all remote access. | **PR.AA-01** | Identities and credentials for authorized users, services, and hardware are managed. |
| **RSK-03** | Unpatched Windows domain controller. | Implement automated patch management with a 7-day SLA for critical CVEs. | **ID.RA-01** | Vulnerabilities in assets are identified, validated, and recorded. |
| **RSK-04** | Employee falls for targeted phishing email. | Deploy EDR and conduct quarterly phishing simulations. | **PR.AT-01** | Personnel are provided with security awareness and training. |
| **RSK-05** | Third-party software vendor is breached. | Require annual SOC 2 Type II reports and conduct security reviews. | **GV.SC-04** | Suppliers are evaluated and monitored for their cybersecurity posture. |

> **Analyst Note:** By mapping these technical controls to NIST CSF 2.0, the engineering teams can implement single controls (like MFA) that simultaneously satisfy multiple compliance audits (such as SOC 2 CC6.1 and ISO 27001 A.9.4.2).
