# Tamil Handwritten OCR Flask App

This Flask web application allows users to upload images of Tamil handwritten text and processes them using OCR (Optical Character Recognition) with Tesseract. The app then preprocesses the text, generates a word cloud, and attempts to correct jumbled sentences using a BERT model.

## Features

- Image upload for Tamil handwritten text
- OCR processing using Tesseract
- Text preprocessing (punctuation removal, number removal, tokenization)
- Word cloud generation
- Text correction using BERT model
- Web-based user interface

## Prerequisites

- Python 3.7+
- Tesseract OCR installed on your system
- Tamil language pack for Tesseract

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   # Activate on Windows:
   venv\Scripts\activate
   # Activate on Linux/Mac:
   source venv/bin/activate
   ```
4. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

5. Install Tesseract OCR:
   - Download and install from: https://github.com/UB-Mannheim/tesseract/wiki
   - Download Tamil language data (`tam.traineddata`) from: https://github.com/tesseract-ocr/tessdata/raw/main/tam.traineddata
   - Place the `tam.traineddata` file in the `tessdata` directory next to `tesseract.exe`

6. Update the Tesseract path in `processing.py` if necessary:
   ```python
   pytesseract.pytesseract.tesseract_cmd = r'C:\Path\To\tesseract.exe'
   ```
   The code is currently configured for a Windows installation at `C:\Users\Admin\Documents\hand new\New folder\tesseract.exe`

## Usage

1. Run the Flask application:
   ```bash
   python app.py
   ```

2. Open your web browser and go to `http://127.0.0.1:5000`
3. Upload an image of Tamil handwritten text
4. View the OCR results, preprocessed text, word cloud, and corrected text

## Troubleshooting

### Tesseract Issues
- Ensure Tesseract executable path is correct in `processing.py`
- Verify Tamil language data is installed (`tam.traineddata`)
- Test Tesseract installation: `tesseract --version`

### BERT Model Issues
- The BERT model requires internet connection for initial download
- If model fails to load, text correction will show an error message
- The app will still work for OCR, preprocessing, and word cloud generation

### Font Issues
- Word cloud uses Nirmala font (`C:\Windows\Fonts\Nirmala.ttf` on Windows)
- Ensure the font is available on your system

## Project Structure

```
tamil_ocr_flask/
├── app.py              # Main Flask application
├── processing.py       # OCR and text processing functions
├── requirements.txt    # Python dependencies
├── templates/
│   ├── index.html      # Upload form
│   └── results.html    # Results display
├── static/             # Static files (word clouds, etc.)
├── uploads/            # Uploaded images
└── README.md           # This file
```

## Dependencies

- Flask: Web framework
- pytesseract: Tesseract OCR Python wrapper
- Pillow: Image processing
- transformers: BERT model for text correction
- wordcloud: Word cloud generation
- And other NLP libraries for Tamil text processing

## Note

The BERT model used for text correction may need fine-tuning for optimal performance on jumbled Tamil sentences. The current implementation provides a basic correction attempt.

## License

This project is open-source. Feel free to modify and distribute.
