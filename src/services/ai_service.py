import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_memory_prompt(patient_name: str, memories: list[str]) -> str:
    """
    Generate a reflective memory prompt for a patient
    """
    memory_text = "\n".join(f"- {m}" for m in memories)

    prompt = f"""
You are a cognitive memory assistant.

Patient name: {patient_name}

Known memories:
{memory_text}

Task:
Generate a gentle, emotionally supportive prompt that may help
the patient recall additional related memories.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You assist with memory recall therapy."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content.strip()