import anthropic
import os

client = anthropic.Anthropic(
    api_key=os.getenv("CLAUDE_API_KEY")
)

def generate_design_system(content):

    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1200,
        messages=[
            {
                "role": "user",
                "content": f'''
                Create a full design system based on:

                {content}

                Include:
                1. Typography
                2. Color palette
                3. UI style
                4. Logo direction
                5. Packaging style
                '''
            }
        ]
    )

    return response.content[0].text