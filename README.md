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
