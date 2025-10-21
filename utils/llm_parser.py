import google.generativeai as genai
import os
from PIL import Image
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

PROMPT_TEMPLATE = """
Extract structured data from this shopping receipt image.
Return output as JSON with these fields:
store_name, date, items (list of {{name, quantity, price}}), total, and payment_method.
"""

def parse_receipt_image_with_gemini(image_path: str):
    model = genai.GenerativeModel("gemini-2.5-flash")

    image = Image.open(image_path)
    prompt = PROMPT_TEMPLATE

    response = model.generate_content(
        [prompt, image],
        generation_config={"response_mime_type": "application/json"},
    )

    return response.text
