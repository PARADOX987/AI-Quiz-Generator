import os
import json
import google.generativeai as genai
from typing import Dict, Any

API_KEY = "YOUR_GEMINI_API_KEY"

# Configure Gemini client
genai.configure(api_key=API_KEY)

def generate_challenge_with_ai(difficulty: str) -> Dict[str, Any]:
    system_prompt = f"""
You are an expert coding challenge creator.
Generate a {difficulty} difficulty multiple-choice coding question.

Return the challenge in **strict JSON** with this format:
{{
    "title": "Problem statement including input and output description",
    "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
    "correct_answer_id": 0,
    "explanation": "Detailed explanation of why the correct answer is right"
}}

- Make all options plausible.
- Only one option should be correct.
- Randomize which index is correct.
- Return JSON only, no extra text or markdown.
"""

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")

        response = model.generate_content(
            f"{system_prompt}",
            generation_config={"temperature": 0.7}
        )

        # Gemini response text
        content = response.candidates[0].content.parts[0].text.strip()

        # Remove code fences if present
        if content.startswith("```"):
            content = "\n".join(content.split("\n")[1:-1])

        challenge_data = json.loads(content)

        # Validate required fields
        required_fields = ["title", "options", "correct_answer_id", "explanation"]
        for field in required_fields:
            if field not in challenge_data:
                raise ValueError(f"Missing required field: {field}")

        return challenge_data

    except Exception as e:
        print("⚠️ Error generating challenge:", e)
        # Fallback challenge
        return {
            "title": "Fallback: Basic Python List Operation",
            "options": [
                "my_list.append(5)",
                "my_list.add(5)",
                "my_list.push(5)",
                "my_list.insert(5)",
            ],
            "correct_answer_id": 0,
            "explanation": "In Python, append() is the correct method to add an element to the end of a list."
        }

# Example usage
if __name__ == "__main__":
    challenge = generate_challenge_with_ai("easy")
    print(json.dumps(challenge, indent=4))
