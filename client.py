from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get your API key 
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("❌ ERROR: API key not found. Add GOOGLE_API_KEY=your_key to .env")

client = genai.Client(api_key=API_KEY)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="You are Jarvis, a helpful AI assistant. Explain how AI works in a few words."
)

print(response.text)

