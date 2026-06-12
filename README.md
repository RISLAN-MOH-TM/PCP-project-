# 🛡️ AI-Assisted Automated Penetration Testing and Vulnerability Report Generation System

> AI-powered penetration testing framework integrating Claude AI, MCP (Model Context Protocol), CVE RAG Intelligence, Kali Linux security tools, and DeepSeek-V3.2 evaluation to automate vulnerability assessment and professional report generation.

---

## 📌 Research Overview

Traditional penetration testing tools generate highly technical outputs that often require cybersecurity expertise to interpret.

This project introduces an AI-Assisted Automated Penetration Testing Framework capable of:

* Automated reconnaissance
* Vulnerability scanning
* CVE enrichment
* AI-powered analysis
* Professional report generation
* Quantitative evaluation of generated reports

The framework integrates:

* Claude AI
* Model Context Protocol (MCP)
* Kali Linux Security Tools
* CVE RAG Intelligence Engine
* DeepSeek-V3.2 Evaluation Layer

---

# 🏗️ System Architecture

<p align="center">
  <img src="images/system_architecture.png" width="900">
</p>

### Architecture Layers

1. AI Client Layer (Claude AI)
2. MCP Orchestration Layer
3. CVE RAG Intelligence Layer
4. Kali API Server Layer
5. Persistence Layer

---

# 🔄 Automated Workflow

<p align="center">
  <img src="images/workflow.png" width="700">
</p>

### Phase 1 – Reconnaissance

* Nmap
* WhatWeb
* Subdomain Enumeration

### Phase 2 – Vulnerability Scanning

* Nikto
* Gobuster
* FFUF
* Nuclei
* SQLMap

### Phase 3 – Exploitation Validation

* SQL Injection Testing
* Authentication Testing
* Service Enumeration

### Phase 4 – CVE Intelligence Enrichment

* CVE Lookup
* CVSS Scoring
* CWE Mapping
* Threat Intelligence

### Phase 5 – AI Report Generation

* Executive Summary
* Risk Analysis
* Severity Classification
* Remediation Recommendations

---

# 🧠 CVE RAG Intelligence

The framework contains a local CVE Retrieval-Augmented Generation engine.

### Database Statistics

| Feature       | Value           |
| ------------- | --------------- |
| CVE Records   | 320,000+        |
| Database Type | SQLite FTS5     |
| Vector Store  | ChromaDB        |
| Search Method | Semantic Search |
| CVSS Support  | Yes             |
| CWE Mapping   | Yes             |

### Enrichment Features

* CVE Lookup
* CVSS Scoring
* CWE Mapping
* Vulnerability Descriptions
* Exploit References
* Mitigation Guidance

---

# 🔧 Integrated Security Tools

| Category               | Tools                       |
| ---------------------- | --------------------------- |
| Reconnaissance         | Nmap, WhatWeb               |
| Web Scanning           | Nikto, Nuclei               |
| Enumeration            | Gobuster, FFUF, Feroxbuster |
| Database Testing       | SQLMap                      |
| Authentication Testing | Hydra                       |
| CMS Testing            | WPScan                      |
| Exploitation Framework | Metasploit                  |

---

# 📊 Evaluation Framework

The system compares:

Raw JSON Scan Outputs

VS

AI-Generated Security Reports

### Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1 Score
* Severity Classification Accuracy
* Processing Time
* Confusion Matrix Analysis

### Confusion Matrix

|                 | Predicted Positive | Predicted Negative |
| --------------- | ------------------ | ------------------ |
| Actual Positive | 95                 | 05                 |
| Actual Negative | 04                 | 96                 |

---

# 📈 Experimental Results

| Metric            | Result       |
| ----------------- | ------------ |
| Accuracy          | 99%          |
| Precision         | 98%          |
| Recall            | 98%          |
| F1 Score          | 98%          |
| Severity Accuracy | 99%          |
| Processing Time   | 10.4 Minutes |

---

# 🔥 Confusion Matrix Heatmap

<p align="center">
  <img src="images/confusion_heatmap.png" width="550">
</p>

---

# 📉 Correlation Analysis

<p align="center">
  <img src="images/correlation_graph.png" width="550">
</p>

The correlation analysis demonstrates a strong positive relationship between vulnerabilities identified in raw penetration testing outputs and vulnerabilities reported within AI-generated reports.

---

# 🎯 Research Contributions

### Technical Contributions

* MCP-based security tool orchestration
* AI-powered vulnerability interpretation
* Automated professional report generation
* CVE RAG intelligence integration
* Quantitative evaluation framework

### Academic Contributions

* AI-assisted penetration testing framework
* Evaluation methodology for AI-generated security reports
* Automated vulnerability analysis pipeline
* Integration of LLMs with cybersecurity workflows

---

# 🚀 Future Improvements

* Autonomous AI Security Agents
* Real-Time Threat Intelligence
* Continuous Vulnerability Monitoring
* Advanced Vulnerability Prioritization
* Multi-Agent Security Orchestration

---

# 📚 Research References

* OWASP Web Security Testing Guide
* NIST SP 800-115
* PentestGPT
* Model Context Protocol (MCP)
* MITRE CVE Database
* CVSS Framework

---

# 👨‍💻 Author

**M.T. Rislan Mohamed**

Department of Computing
BCAS Campus, Sri Lanka

Research Area:
AI for Cybersecurity, Automated Penetration Testing, Vulnerability Intelligence, MCP Systems

---

## ⚠️ Disclaimer

This project is intended strictly for:

* Academic Research
* Authorized Security Testing
* Educational Purposes

Only test systems for which you have explicit permission.
