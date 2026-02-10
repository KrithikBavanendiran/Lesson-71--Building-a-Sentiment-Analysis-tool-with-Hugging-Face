from transformers import pipeline

# Load the default sentiment analysis model

sentiment_pipeline = pipeline("sentiment-analysis")

# Analyze text

data = ["I love using Hugging Face for NLP tasks!", "The service was terrible and I am very disappointed."]

results = sentiment_pipeline(data)

# Print results

print(results)