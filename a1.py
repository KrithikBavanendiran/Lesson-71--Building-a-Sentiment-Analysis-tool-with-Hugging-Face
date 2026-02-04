# import requests
# from  config import YOUR_API_KEY_HERE

# api_url = "https://api-inference.huggingface.co/models/sentiment-roberta-large-english"

# headers={"Authorization": f"Bearer {YOUR_API_KEY_HERE}"}
# text=input("Enter the text to analyze: ")
# response = requests.post(api_url, headers=headers, json={"inputs": text})
# print(response)
# if response.status_code == 200:
#     result = response.json()
#     print(f'Sentiment: {result[0][0]["label"]}, with confidence score: {result[0][0]["score"]}')
# else:
#     print(f"Error: {response.status_code}")

from transformers import pipeline

# Load the default sentiment analysis model

sentiment_pipeline = pipeline("sentiment-analysis")

# Analyze text

data = ["I love using Hugging Face for NLP tasks!", "The service was terrible and I am very disappointed."]

results = sentiment_pipeline(data)

# Print results

print(results)
