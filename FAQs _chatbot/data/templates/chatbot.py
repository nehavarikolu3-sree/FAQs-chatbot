import pandas as pd
import nltk
import string

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('stopwords')

data = pd.read_csv('data/faqs.csv')

questions = data['question'].tolist()
answers = data['answer'].tolist()

def preprocess(text):
    text = text.lower()

    tokens = text.split()

    stop_words = set(stopwords.words('english'))

    tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    return " ".join(tokens)

processed_questions = [
    preprocess(q)
    for q in questions
]

vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(
    processed_questions
)

def get_response(user_question):

    user_question = preprocess(user_question)

    user_vector = vectorizer.transform(
        [user_question]
    )

    similarities = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match = similarities.argmax()

    confidence = similarities[0][best_match]

    if confidence < 0.2:
        return "Sorry, I couldn't understand your question."

    return answers[best_match]