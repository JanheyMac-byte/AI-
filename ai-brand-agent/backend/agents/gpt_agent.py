from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_brand_strategy(brand, industry, audience, style):

    prompt = f'''
    Generate a complete brand strategy.

    Brand: {brand}
    Industry: {industry}
    Audience: {audience}
    Style: {style}

    Output:
    1. Brand positioning
    2. Slogan
    3. User persona
    4. Brand keywords
    '''

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content