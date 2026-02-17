# WAUR - Wireless/Web Audit & Universal Research

WAUR is a Multi-Agent System (MAS) designed for automated security audits. Built on **LangGraph** and powered by **Google Gemini 2.0 Flash**, it orchestrates specialized AI agents to perform reconnaissance, static analysis (SAST), dynamic testing (DAST), and professional reporting.

## 🚀 Features
- **Multi-Agent Orchestration**: Specialized agents for Recon, SAST, DAST, Judge (Triage), and Rapporteur.
- **AI-Powered Reasoning**: Uses Gemini 2.0 Flash for deep qualitative analysis of security findings.
- **Safety First**: Integrated `ScopeManager` to prevent unauthorized scans.
- **Modular Design**: Easy integration of tools like Nmap, Semgrep, and OWASP ZAP.

## 🛠️ Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Medoune-ops/WAUR.git
   cd WAUR
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\\Scripts\\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   Create a `.env` file based on the template:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key
   OPENAI_API_KEY=your_openai_api_key
   AUTHORIZED_DOMAINS=localhost,127.0.0.1,testphp.vulnweb.com
   ```

## 🖥️ Usage
Run the main orchestrator:
```bash
python main.py
```

## 📄 License
This project is for educational and ethical security testing purposes only.
