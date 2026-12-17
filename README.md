# Grok Telemetry & Embedded Log Diagnostics Agent

A lightweight CLI and agentic diagnostic tool powered by **Grok (`grok-4.7`)** via the xAI Responses API. Built to parse raw sensor telemetry, navigation filter warnings, and C/C++ runtime logs into structured root-cause reports.

## Features
- **Structured Anomaly Triage:** Converts noisy serial/telemetry streams into actionable JSON diagnostics.
- **OpenAI-Compatible xAI Endpoint:** Uses `https://api.x.ai/v1` with `grok-4.7` reasoning.

## Quickstart
```bash
pip install -r requirements.txt
export XAI_API_KEY="your_xai_api_key"
python analyzer.py

### Step 3: Push them to your GitHub repo (`grok-telemetry-assistant`)
Run this right after:

```powershell
git init
git add .gitignore requirements.txt analyzer.py README.md
git commit -m "Add Grok 4.7 telemetry diagnostics agent"
git branch -M main
git remote add origin https://github.com/kryana1357/grok-telemetry-assistant.git
git push -u origin main --force
