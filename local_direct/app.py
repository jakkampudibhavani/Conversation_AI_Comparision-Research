import time
import requests
from common.config import OLLAMA_URL, OLLAMA_MODEL, CSV_LOG_PATH
from common.logger import log_interaction


def get_ollama_response(user_text: str) -> tuple[str, float]:
    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {"role": "user", "content": user_text}
        ],
        "stream": False
    }

    start_time = time.time()
    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    llm_latency = time.time() - start_time

    data = response.json()
    bot_text = data["message"]["content"]

    return bot_text, llm_latency


def main():
    print("Local Direct Chatbot using Ollama")
    print("Type 'exit' to stop.\n")

    while True:
        user_text = input("You: ").strip()

        if user_text.lower() == "exit":
            print("Exiting chatbot.")
            break

        e2e_start = time.time()

        try:
            bot_text, llm_latency = get_ollama_response(user_text)
            e2e_latency = time.time() - e2e_start

            print(f"Bot: {bot_text}\n")

            log_interaction(
                csv_path=CSV_LOG_PATH,
                architecture="local_direct",
                user_text=user_text,
                bot_text=bot_text,
                stt_latency_s=0,
                llm_latency_s=round(llm_latency, 4),
                tts_latency_s=0,
                e2e_latency_s=round(e2e_latency, 4),
                success=True
            )

        except Exception as e:
            e2e_latency = time.time() - e2e_start
            print(f"Error: {e}\n")

            log_interaction(
                csv_path=CSV_LOG_PATH,
                architecture="local_direct",
                user_text=user_text,
                bot_text="",
                stt_latency_s=0,
                llm_latency_s=0,
                tts_latency_s=0,
                e2e_latency_s=round(e2e_latency, 4),
                success=False,
                error_stage="llm_call",
                error_message=str(e)
            )


if __name__ == "__main__":
    main()