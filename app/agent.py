from openai import OpenAI
from app.config import settings
import json
client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=settings.hf_api_token,
)


def analyze_intake(raw_text: str) -> dict:
    completion  = client.chat.completions.create(
        model = "Qwen/Qwen2.5-72B-Instruct",
        messages=[{"role": "user", "content":f"""You are a medical triage assistant.
        Analyze the patient report below and return ONLY a valid JSON object.
        No additional text. No markdown. No code blocks. Just the JSON.

        The JSON must contain exactly these fields:
        - "symptoms": list of strings with the mentioned symptoms
        - "urgency": string, must be exactly one of: "low", "medium" or "high"
        - "suggested_specialty": string with the recommended medical specialty
        - "red_flags": list of strings with serious warning signs, can be empty []
        - "summary": string with a one-sentence clinical summary of the report

        Patient report:
        {raw_text}
        """
        }]
    )
    texto = completion.choices[0].message.content

    try:
        response = json.loads(texto)
        return response

    except json.JSONDecodeError:
        raise ValueError(f"LLM retornou resposta inválida: {texto}")
    
