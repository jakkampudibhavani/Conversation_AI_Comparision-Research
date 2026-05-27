import csv
import os
from datetime import datetime

HEADER = [
    "timestamp",
    "architecture",
    "user_text",
    "bot_text",
    "stt_latency_s",
    "llm_latency_s",
    "tts_latency_s",
    "e2e_latency_s",
    "success",
    "error_stage",
    "error_message"
]

def log_interaction(
    csv_path,
    architecture,
    user_text,
    bot_text,
    stt_latency_s,
    llm_latency_s,
    tts_latency_s,
    e2e_latency_s,
    success,
    error_stage="",
    error_message=""
):
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    file_exists = os.path.isfile(csv_path)

    with open(csv_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(HEADER)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            architecture,
            user_text,
            bot_text,
            stt_latency_s,
            llm_latency_s,
            tts_latency_s,
            e2e_latency_s,
            success,
            error_stage,
            error_message
        ])