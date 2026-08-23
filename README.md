# AI-Based Sentiment Analysis

## 📌 Project Overview

AI-Based Sentiment Analysis is a Natural Language Processing (NLP) application that analyzes text and identifies whether the sentiment expressed is **Positive, Negative, or Neutral**.

The application uses the **VADER Sentiment Analyzer** from the NLTK library and provides an interactive web interface using **Streamlit**.

---

## 🎯 Objective

The objective of this project is to understand how Artificial Intelligence and Natural Language Processing can be used to analyze text and identify sentiment.

The application can:

* Accept text as input from the user
* Analyze the given text
* Calculate the sentiment score
* Classify the sentiment as Positive, Negative, or Neutral
* Display the result through an interactive web application

---

## 🛠️ Technologies Used

* **Python**
* **NLTK**
* **VADER Sentiment Analyzer**
* **Streamlit**

---

## 🧠 What is VADER?

VADER stands for **Valence Aware Dictionary and sEntiment Reasoner**.

It is a rule-based sentiment analysis tool available through NLTK. VADER is designed to analyze the sentiment of text and is particularly useful for short texts such as reviews, comments, messages, and social media content.

VADER produces four sentiment scores:

* `Positive`
* `Negative`
* `Neutral`
* `Compound`

The **compound score** represents the overall sentiment of the text and ranges from **-1 to +1**.

### Sentiment Classification

| Compound Score             | Sentiment |
| -------------------------- | --------- |
| `>= 0.05`                  | Positive  |
| `<= -0.05`                 | Negative  |
| Between `-0.05` and `0.05` | Neutral   |

---

## 📚 What is VADER Lexicon?

VADER uses a predefined sentiment dictionary called the **VADER Lexicon**.

The lexicon contains words and their associated sentiment information.

For example:

```text
amazing  → Positive
excellent → Positive
love      → Positive
bad       → Negative
terrible  → Negative
hate      → Negative
```

The VADER lexicon is downloaded using:

```python
nltk.download("vader_lexicon")
```

A separate sentiment training dataset is **not required** for this project because VADER already provides its predefined sentiment lexicon.

---

## 🔄 Project Workflow

```text
User enters text
       ↓
Streamlit receives input
       ↓
VADER Sentiment Analyzer
       ↓
VADER Lexicon + Sentiment Rules
       ↓
Compound Score
       ↓
Sentiment Classification
       ↓
Positive / Negative / Neutral
       ↓
Result displayed to user
```

---

## 📂 Project Structure

```text
AI-Based Sentiment Analysis/
│
├── app.py
├── requirements.txt
├── README.md
└── screenshots/
    ├── positive.png
    ├── negative.png
    └── neutral.png
```

---

## 💻 Application Code

The main application is implemented in `app.py`.

```python
import streamlit as st
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

nltk.download("vader_lexicon")

sia = SentimentIntensityAnalyzer()

st.set_page_config(
    page_title="AI Sentiment Analysis",
    page_icon="😊"
)

st.title("🤖 AI-Based Sentiment Analysis")

st.write(
    "Enter a sentence below to analyze whether the sentiment "
    "is Positive, Negative, or Neutral."
)

text = st.text_area(
    "Enter your text:",
    placeholder="Example: I really enjoyed this product!"
)

if st.button("Analyze Sentiment"):

    if text.strip():

        scores = sia.polarity_scores(text)
        compound_score = scores["compound"]

        if compound_score >= 0.05:
            sentiment = "Positive 😊"
        elif compound_score <= -0.05:
            sentiment = "Negative 😞"
        else:
            sentiment = "Neutral 😐"

        st.subheader("Sentiment Result")

        st.success(sentiment)

        st.write("Compound Score:", compound_score)

    else:
        st.warning("Please enter some text.")
```

---

## 📦 Installation

First, open the project directory in PowerShell or Command Prompt.

If the folder name contains spaces, use quotation marks:

```powershell
cd "AI-Based Sentiment Analysis"
```

Install the required libraries:

```powershell
pip install streamlit nltk
```

Download the VADER lexicon:

```powershell
python -c "import nltk; nltk.download('vader_lexicon')"
```

---

## ▶️ How to Run

Run the following command:

```powershell
streamlit run app.py
```

The application will start locally.

Open the following URL in your browser if it does not open automatically:

```text
http://localhost:8501
```

---

## 🧪 Sample Texts Used for Testing

### Positive

```text
I absolutely love this product!
```

Expected result:

```text
Positive
```

### Negative

```text
The product is terrible and I hate it.
```

Expected result:

```text
Negative
```

### Neutral

```text
The package arrived today.
```

Expected result:

```text
Neutral
```

### Mixed / Challenging Sentence

```text
The food tastes good, but it could be much better.
```

This type of sentence can produce a less obvious result because it contains both positive and negative context.

Another challenging example:

```text
I wouldn't say the product is amazing, but it's definitely not terrible.
```

These examples demonstrate that sentiment analysis can become difficult when sentences contain **mixed sentiment, negation, or context-dependent meaning**.

---

## 📸 Screenshots

Screenshots of the working application can be added to the `screenshots` folder.

### Positive Sentiment

![Positive Sentiment Screenshot](screenshots/positive.png)

### Negative Sentiment

![Negative Sentiment Screenshot](./screenshots/negative.png)


### Neutral Sentiment

![Neutral Sentiment Screenshot](./screenshots/neutral.png)

---

## 📊 Example Output

```text
Input:
I really enjoyed this product!

Compound Score:
0.5562

Sentiment:
Positive 😊
```

Another example:

```text
Input:
This product is extremely disappointing.

Compound Score:
-0.4767

Sentiment:
Negative 😞
```

---

## 📁 Dataset / Sample Data

A separate CSV dataset is **not required** for this project.

The application accepts text directly from the user, and sample sentences are used to test the application.

The project uses the **VADER Lexicon**, which is a predefined sentiment resource provided through NLTK.

---

## ⚠️ Limitations

Although VADER performs well on many short and straightforward texts, it may not correctly understand every type of sentence.

Some challenging cases include:

* Sarcasm
* Complex negation
* Double negation
* Mixed sentiment
* Context-dependent statements
* Very long or highly technical text

For example:

```text
"I wouldn't say the product is amazing, but it's definitely not terrible."
```

A rule-based sentiment analyzer may interpret this differently from a human.

Therefore, VADER should be considered a simple and efficient sentiment-analysis approach rather than a complete human-level language-understanding system.

---

## 🚀 Possible Future Improvements

The project can be improved by:

* Adding a larger real-world review dataset
* Comparing VADER with Machine Learning models
* Using TF-IDF and Logistic Regression
* Using Naive Bayes classification
* Adding Transformer-based models
* Adding sentiment charts and visualizations
* Supporting multiple languages
* Deploying the application online
* Adding sentiment history and analytics

---

## 🎓 Learning Outcomes

Through this project, I learned:

* Fundamentals of Natural Language Processing
* Sentiment analysis
* VADER sentiment analysis
* Sentiment scoring using compound scores
* Working with NLTK
* Building an interactive application using Streamlit
* Handling user input in a Python web application
* Understanding the limitations of rule-based NLP systems

---

## ✅ Conclusion

This project demonstrates how Artificial Intelligence and Natural Language Processing can be used to analyze the sentiment of text.

The application provides a simple interface where users can enter text and receive a sentiment classification as **Positive, Negative, or Neutral**.

VADER makes the project easy to implement because it provides a predefined sentiment lexicon and does not require the creation or training of a separate dataset.

---

## 👨‍💻 Author

**Mahendra Achari**

AI/ML Engineer | Python | NLP | Generative AI

---

## 📌 Project Submission

The project submission includes:

* ✅ Complete source code
* ✅ Sample texts used for testing
* ✅ GitHub repository
* ✅ Screenshots of the working application
* ✅ Project explanation
* ✅ Requirements file
* ✅ README documentation
