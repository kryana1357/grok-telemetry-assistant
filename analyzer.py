import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

SYSTEM_PROMPT = """
You are an embedded systems and telemetry diagnostics agent.
Analyze raw flight/sensor logs or C crash dumps and return strict JSON with:
- "severity": "INFO" | "WARN" | "CRITICAL"
- "anomalies": list of detected sensor, timing, or memory issues
- "root_cause_hypothesis": concise engineering explanation
- "recommended_patch": concrete code or config fix
"""

def analyze_log(log_text: str) -> str:
    response = client.responses.create(
        model="grok-4.7",
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Analyze this telemetry/debug log:\n\n{log_text}"}
        ],
    )
    return response.output_text

if __name__ == "__main__":
    sample_log = (
        "[1042.11] IMU_RAW: accel_z=-9.81 gyro_x=0.02\n"
        "[1042.15] GPS_STATUS: fix_type=1 sat_visible=3 hdop=9.4\n"
        "[1042.18] EKF_WARN: innovation variance exceeded threshold on pos_z (4.82m)\n"
        "[1042.20] WATCHDOG: task_nav overrun 14ms > 10ms budget"
    )
    input_data = sys.stdin.read().strip() if not sys.stdin.isatty() else sample_log
    print(analyze_log(input_data))
