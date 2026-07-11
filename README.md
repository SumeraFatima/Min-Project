# Fake News Detection Using Machine Learning
### B.Tech Computer Science & Engineering Mini Project
**Institution:** JB Institute of Engineering and Technology (JBIET)  
**Developer:** Sumera Fatima  

A complete, professional, and responsive web application designed for predicting the authenticity of news articles using Natural Language Processing (NLP) and Machine Learning algorithms.

---

## 🛠️ Technology Stack

* **Frontend:** HTML5, CSS3 (Vanilla design system with dark mode), JavaScript (ES6+), Chart.js
* **Backend:** Python Flask
* **Machine Learning:** Scikit-learn, TF-IDF Vectorizer, Passive Aggressive Classifier
* **Database:** SQLite3 (Query audit logging)

---

## 🌟 Key Features

1. **Text Analysis Engine:** Paste any article to evaluate its authenticity with sub-second response times.
2. **Confidence Metrics:** Returns a clear percentage score based on classifier margin distance.
3. **NLP Explanation (XAI):** Extracts and highlights trusted vs. suspicious vocabularies from model weights (coefficients).
4. **URL Content Scraping:** Directly paste news links (e.g., BBC, Yahoo). The system extracts content and classifies it automatically.
5. **Media Authenticity Mock:** Dedicated tabs for Image and Video file inspect analysis (simulated convolutional/recurrent neural network models for future expansion).
6. **Live Verified Feed:** Serves real-time verified articles dynamically queried from news RSS feeds.
7. **SQLite Query Audit:** Full log of past searches with search queries, prediction tags, CSV exporting, and row deleting features.
8. **Interactive Visualizations:** Chart.js dashboards showing total distribution ratio, topic-wise accuracy, and monthly request counts.
9. **Academic PDF Generation:** Print formatted reports complete with institutional headers (JBIET letterheads) and verification gauges.
10. **Dual Theme UI:** Sleek Light and Dark modes with responsive styling for mobile, tablet, and desktop viewports.

---

## 🚀 Setup and Launch

### 1. Prerequisite Installations
Verify that Python is installed and run:
```bash
pip install flask beautifulsoup4 requests scikit-learn pandas numpy
```

### 2. Run the Application
Navigate to the directory:
```bash
cd C:\Users\sumer\.gemini\antigravity\scratch\fake_news_detector
```
Start the Flask server:
```bash
python app.py
```

### 3. Open Dashboard
Open your web browser and navigate to:
[http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## 🧠 Machine Learning Model Training

The application runs on a pre-trained TF-IDF vectorizer and Passive Aggressive Classifier saved as pickle files (`vectorizer.pkl` & `model.pkl`).

* **Synthetic Demonstration Fallback:** If the app runs without external files, it automatically trains a highly optimized mock dataset containing representative real and fake news texts so it is immediately operational.
* **Full Dataset Training:**
  To train the classifier on the full Kaggle dataset:
  1. Download the Kaggle **Fake and Real News Dataset** (`Fake.csv` & `True.csv`).
  2. Place `Fake.csv` and `True.csv` directly into the project root directory (`fake_news_detector/`).
  3. Run the training script:
     ```bash
     python train_model.py
     ```
  4. The script will preprocess the data, combine titles and text, train the Passive Aggressive Classifier, output the test accuracy, and overwrite the model pickle files.
