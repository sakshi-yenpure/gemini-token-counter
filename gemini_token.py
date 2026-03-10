from google import genai

# Create client
client = genai.Client(api_key="YOUR_API_KEY")

text = "Generative AI is transforming software engineering."

# Count tokens
response = client.models.count_tokens(
    model="gemini-2.0-flash",
    contents=text
)

print("Total tokens:", response.total_tokens)