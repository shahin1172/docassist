import os
from google import genai
from google.genai.errors import APIError, ClientError, ServerError
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")

)
try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain Artificial Intelligence in one simple sentence.",
        config=genai.types.GenerateContentConfig(
            system_instruction="Always answer in Persian."
        )
    )

    print("Answer:", response.text)

    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Output tokens:", response.usage_metadata.candidates_token_count)
    print("Total tokens:", response.usage_metadata.total_token_count)

    print("Finish reason:", response.candidates[0].finish_reason)

except ClientError as error:
    print("Client error occurred:")
    print(error)

except ServerError as error:
    print("Server error occurred:")
    print(error)

except APIError as error:
    print("API error occurred:")
    print(error)

except Exception as error:
    print("Unexpected error occurred:")
    print(error)