import google.generativeai as genai
import os

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-pro")

def analyze_visual_trends(industry):

    prompt = f'''
    Analyze visual design trends in the {industry} industry.

    Include:
    1. Color trends
    2. UI trends
    3. Packaging styles
    4. Gen Z aesthetics
    '''

    response = model.generate_content(prompt)

    return response.text