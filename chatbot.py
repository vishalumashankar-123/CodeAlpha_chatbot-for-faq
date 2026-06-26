import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq_data import faqs

# Download required resources (first run only)
nltk.download('punkt_tab')
nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

# Text preprocessing
def preprocess(text):
    tokens = word_tokenize(text.lower())

    filtered = [
        word for word in tokens
        if word.isalnum() and word not in stop_words
    ]

    return " ".join(filtered)

# Prepare FAQ questions
questions = list(faqs.keys())

processed_questions = [
    preprocess(question)
    for question in questions
]

# TF-IDF Vectorization
vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(
    processed_questions
)

print("FAQ Chatbot")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    processed_input = preprocess(user_input)

    user_vector = vectorizer.transform(
        [processed_input]
    )

    similarity = cosine_similarity(
        user_vector,
        faq_vectors
    )

    best_match = similarity.argmax()

    answer = list(faqs.values())[best_match]

    print("Chatbot:", answer)