# vuln-config-analyzer

AI-powered security configuration analyzer that detects vulnerabilities in Linux/network config files using a local LLM.

## Description

This tool analyzes system and network configuration files (e.g. `sshd_config`, firewall rules, environment files) and detects common security misconfigurations using a locally-run LLM via Ollama. It combines AI-based contextual analysis with structured JSON output, then renders the findings as a readable Markdown security report.

The project was built as a hands-on exploration of combining AI/LLM engineering with practical cybersecurity and systems administration knowledge (network security fundamentals, penetration testing concepts, Linux system hardening).

## Architecture

The tool follows a simple 5-layer pipeline:

```
┌─────────────────┐     ┌──────────────────┐     ┌───────────────────────┐
│   Input file     │ --> │   File loader     │ --> │   Prompt assembly      │
│  (config file)   │     │  (reads content)   │     │ (instructions + file)  │
└─────────────────┘     └──────────────────┘     └───────────┬───────────┘
                                                              │
                                                              v
┌─────────────────┐     ┌──────────────────┐     ┌───────────────────────┐
│  Markdown report  │ <-- │   Report builder   │ <-- │   Local LLM (Ollama)    │
│ (severity, line,  │     │  (parses JSON,     │     │  llama3 via HTTP API   │
│  recommendation)  │     │   formats output)  │     │  returns JSON findings │
└─────────────────┘     └──────────────────┘     └───────────────────────┘
```

**Modules:**
- `file_loader.py` — reads and validates input files (config files, prompt templates), raising clear errors on missing/unreadable files
- `llm_analyzer.py` — assembles the system prompt + file content, sends it to the local Ollama API (`/api/generate`), and returns the raw model response
- `report.py` — parses the LLM's JSON output and generates a human-readable Markdown report with severity icons
- `main.py` — CLI entry point, wires everything together via `sys.argv`

## Tech stack

- **Python 3.14**
- **Ollama** — running `llama3` locally, exposed via HTTP API on `localhost:11434`
- **`requests`** — for HTTP communication with the local LLM API
- Prompt engineering (structured JSON output, severity classification)

## How to install

```bash
git clone https://github.com/marfern3/vuln-config-analyzer.git
cd vuln-config-analyzer
python -m venv venv
venv\Scripts\activate      # on Windows
pip install -r requirements.txt
```

Make sure [Ollama](https://ollama.com) is installed and running with the `llama3` model:
```bash
ollama pull llama3
```

Verify it's running correctly:
```bash
curl http://localhost:11434/api/tags -UseBasicParsing
```

## Usage

```bash
python src/main.py samples/ejemplo.conf
```

This will:
1. Load the security audit prompt from `prompts/security_audit.txt`
2. Load the target configuration file
3. Send both to the local LLM for analysis
4. Print a formatted Markdown security report to the console

## Example output

Given a sample `sshd_config` with common misconfigurations:

```
# sshd_config example
PermitRootLogin yes
PasswordAuthentication yes
Port 22
PubkeyAuthentication no
X11Forwarding yes
```

The tool produces:

![example-output](docs/example-output.png)

## Known limitations

- The LLM (`llama3`, base model, no fine-tuning) can inconsistently detect vulnerabilities that require reasoning about combinations of directives — for example, `PasswordAuthentication yes` is only meaningfully risky when `PubkeyAuthentication` is not properly configured, and the model doesn't always connect the two.
- Results can vary slightly between runs due to LLM non-determinism, even with `stream: false`.
- The tool currently relies entirely on LLM judgment with no deterministic fallback, meaning known, well-defined patterns (e.g. `chmod 777`, hardcoded passwords) aren't guaranteed to be caught every time.

## Roadmap

- [ ] Add a complementary regex-based rule layer for deterministic pattern matching (hybrid LLM + static analysis approach)
- [ ] Support additional config file types (iptables rules, `.env` files, Apache/Nginx configs)
- [ ] Add automated test suite with known-vulnerable sample files
- [ ] Optional web interface (Streamlit) for non-CLI users
- [ ] Support for larger/alternative local models for comparison (Mistral, etc.)

## Author

Built by Marco ([@marfern3](https://github.com/marfern3)) as a portfolio project combining AI engineering, network administration (ASIR), and cybersecurity fundamentals.