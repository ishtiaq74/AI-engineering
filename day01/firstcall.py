import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()


def call_gemini(prompt: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set in environment")

    client = genai.Client(api_key=api_key)
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return getattr(response, "text", str(response))
    except Exception as e:
        return f"API call failed: {e}"


def inspect_raw(prompt: str):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    response = client.models.generate_content(
        model="gemini-2.5-flash",   # keep model consistent
        contents=prompt
    )
    print("\n── Raw response ──")
    print(f"Model:        {response.model_version}")
    print(f"Finish reason:{response.candidates[0].finish_reason}")
    print(f"Input tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Output tokens:{response.usage_metadata.candidates_token_count}")
    print(f"Text:         {response.text}")


if __name__ == "__main__":
    inspect_raw("Say hello in one word.")

    time.sleep(15)  # wait between calls to respect rate limits

    prompt = "Answer in exactly 5 words: what is 2 + 2?"
    print("=" * 50)
    print("Gemini says:")
    print(call_gemini(prompt))