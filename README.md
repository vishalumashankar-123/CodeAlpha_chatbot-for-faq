# FAQ Chatbot

## Overview
The FAQ Chatbot is a simple Python application that answers frequently asked questions using Natural Language Processing (NLP). It preprocesses user input, compares it with a set of predefined FAQs using TF-IDF and cosine similarity, and returns the most relevant answer.

## Features
- Answers predefined frequently asked questions.
- Uses NLTK for text preprocessing.
- Uses TF-IDF vectorization and cosine similarity for matching questions.
- Simple command-line interface.
- Easy to customize by adding new FAQs.

## Technologies Used
- Python
- NLTK
- Scikit-learn

## Project Structure
```
FAQ_Chatbot/
│
├── chatbot.py
├── faq_data.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone or download the project.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

or

```bash
pip install nltk scikit-learn
```

## How to Run

Run the following command in the terminal:

```bash
python chatbot.py
```

Type your question and the chatbot will respond with the most relevant answer. Type `exit` to close the chatbot.

## Sample Questions

- What is your return policy?
- How can I track my order?
- Do you offer cash on delivery?
- How can I contact customer support?
- What payment methods are accepted?

## Future Improvements

- Add a graphical user interface (GUI).
- Support voice input and speech output.
- Connect to a database for dynamic FAQs.
- Improve intent recognition using advanced NLP models.
