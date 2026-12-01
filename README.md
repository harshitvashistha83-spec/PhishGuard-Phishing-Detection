# PhishGuard – AI-Based Phishing Website Detection

**Student:** Harshit Vashist  
**University Roll No.:** 241302191  
**Class:** B.Tech 3rd Year (Computer Science & Engineering)

## Overview
A learning prototype that extracts lexical features from a URL and classifies it as potentially phishing or likely legitimate using a Random Forest model.

## Important dataset note
`data/phishing_sample.csv` is a **synthetic teaching dataset generated for this project package**. The example evaluation measures learning on a held-out split of this synthetic data only. It is not evidence of real-world detection accuracy and should not be used as a production security control.

## Setup
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Run `pip install -r requirements.txt`.
5. Train the model: `python train_model.py`.
6. Launch the interface: `streamlit run app.py`.

## Files
- `app.py`: Streamlit user interface
- `features.py`: URL feature extraction
- `train_model.py`: training and evaluation pipeline
- `data/phishing_sample.csv`: synthetic example dataset
- `models/`: saved model output after training

## Limitations
The application does not fetch website content, inspect certificates, follow redirects, or analyse page behaviour. Lexical signals can be imitated by attackers and legitimate URLs may look unusual. Do not enter confidential URLs or treat a result as a guarantee.
