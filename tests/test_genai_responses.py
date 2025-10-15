import os
import pytest

USE_REAL_API = True  # toggle to False if you want mock-only runs

# --- Mock responses for offline testing ---
mock_responses = {
    "Explain QA vs QC": "QA ensures the process quality; QC focuses on testing and verifying product quality.",
    "List 3 benefits of CI/CD pipelines": "Automation, faster deployments, and early bug detection."
}

client = None

if USE_REAL_API:
    try:
        from openai import OpenAI, APIError, RateLimitError, APIConnectionError, APITimeoutError
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        print("OpenAI client initialized in REAL API mode")
    except ImportError:
        raise ImportError("Please install the OpenAI SDK: pip install openai")
    except Exception as e:
        print(f"Failed to initialize OpenAI client: {e}")
else:
    print("Running in MOCK mode (no real API calls)")


@pytest.mark.parametrize("prompt,expected_keywords", [
    ("Explain QA vs QC", ["QA", "QC", "testing"]),
    ("List 3 benefits of CI/CD pipelines", ["CI/CD", "automation", "deployment"]),
])
def test_genai_response(prompt, expected_keywords):
    text = ""

    if USE_REAL_API and client:
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
            )
            text = response.choices[0].message.content.strip()

        except (RateLimitError, APIError, APIConnectionError, APITimeoutError) as e:
            print(f"API Error encountered ({type(e).__name__}): {e}")
            text = mock_responses.get(prompt, "")
    else:
        text = mock_responses.get(prompt, "")

    print(f"\nPrompt: {prompt}\nResponse: {text}\n")

    for keyword in expected_keywords:
        assert keyword.lower() in text.lower(), f"Keyword '{keyword}' not found in response!"
