import pytesseract
from PIL import Image
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import nltk
import re
from nltk.corpus import stopwords
import string
from indicnlp.tokenize import indic_tokenize
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, T5Config
import torch
import warnings
from wordcloud import WordCloud
from collections import Counter
import shutil

warnings.filterwarnings("ignore")

# Configure Tesseract path - try multiple common locations
def find_tesseract():
    """Find tesseract executable in common installation paths"""
    # Common installation paths
    common_paths = [
        r'C:\Users\Admin\Downloads\tamil_ocr_flask\tamil_ocr_flask\tesseract.exe',  # Found in Downloads with tam
        r'C:\Program Files\Tesseract-OCR\tesseract.exe',
        r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
        r'C:\Users\Admin\Documents\hand new\New folder\tesseract.exe',  # Your current path
        shutil.which('tesseract')  # Check PATH
    ]

    for path in common_paths:
        if path and os.path.exists(path):
            return path

    # If not found, raise error with helpful message
    raise FileNotFoundError(
        "Tesseract not found. Please install Tesseract OCR from: "
        "https://github.com/UB-Mannheim/tesseract/wiki\n"
        "After installation, ensure tesseract.exe is in your PATH or update the path in this file."
    )

# Set tesseract command
try:
    tesseract_path = find_tesseract()
    pytesseract.pytesseract.tesseract_cmd = tesseract_path
    # Set tessdata directory to the same directory as tesseract.exe
    tessdata_dir = os.path.dirname(tesseract_path)
    pytesseract.pytesseract.tessdata_dir = tessdata_dir
except FileNotFoundError as e:
    print(f"Error: {e}")
    raise

# Load BERT model for text correction
try:
    tokenizer = AutoTokenizer.from_pretrained("l3cube-pune/tamil-bert")
    config = T5Config.from_pretrained("l3cube-pune/tamil-bert")
    model = AutoModelForSeq2SeqLM.from_pretrained("l3cube-pune/tamil-bert", config=config)
    model_loaded = True
except Exception as e:
    print(f"Warning: Could not load BERT model: {e}")
    tokenizer = None
    model = None
    model_loaded = False

def process_image(image_path):
    # Perform OCR
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image, config='--psm 6', lang='tam')

    # Preprocessing
    preprocessed_text = preprocess_text(text)

    # Generate word cloud
    wordcloud_path = generate_wordcloud(preprocessed_text)

    # Correct jumbled sentences
    corrected_text = correct_jumbled_tamil_sentence(preprocessed_text)

    return {
        'original_text': text,
        'preprocessed_text': preprocessed_text,
        'wordcloud_path': wordcloud_path,
        'corrected_text': corrected_text
    }

def preprocess_text(text):
    # Remove punctuation
    text = "".join([t for t in text if t not in string.punctuation])

    # Remove numbers
    text = re.sub(r'\d+', '', text)

    # Tokenize
    tokens = indic_tokenize.trivial_tokenize(text)
    sentence = ' '.join(tokens)

    return sentence

def generate_wordcloud(text):
    allwords = text.split()
    word_freq = Counter(allwords)
    most_common = word_freq.most_common(100)

    if not most_common:
        # If no words found, create a default word cloud with a message
        most_common = [("No text found", 1)]

    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        font_path=r'C:\Windows\Fonts\Nirmala.ttf'
    ).generate_from_frequencies(dict(most_common))

    wordcloud_path = 'static/wordcloud.png'
    wordcloud.to_file(wordcloud_path)

    return wordcloud_path

def correct_jumbled_tamil_sentence(jumbled_sentence):
    if not model_loaded:
        return "BERT model not loaded. Unable to correct the sentence."
    try:
        input_ids = torch.tensor(tokenizer(jumbled_sentence).input_ids)
        output = model.generate(input_ids=input_ids, num_beams=5, length_penalty=2.0)
        corrected_sentence = tokenizer.decode(output[0], skip_special_tokens=True)
        return corrected_sentence
    except Exception as e:
        return f"Unable to correct the sentence: {str(e)}"
