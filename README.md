# SMS-Email-FIltering-Spam-Not-Spam-
📧 Spam Detection System

This repository contains a Spam Detection System implemented in Python using Machine Learning and Natural Language Processing (NLP). The goal of this project is to classify text messages as Spam or Ham (Not Spam) with high accuracy.

📂 Project Overview

Data Preprocessing – Cleaning and preparing text data.

Feature Engineering – Transforming text into numerical representations (Bag of Words, TF-IDF).

Model Training – Applying multiple machine learning models (Naïve Bayes, Logistic Regression, Random Forest, SVM, XGBoost, etc.).

Evaluation – Measuring accuracy, precision, and confusion matrix.

Visualization – Using WordClouds and Seaborn plots to understand patterns in spam vs. ham messages.

📦 Libraries Used

Below is a detailed explanation of each library used in the project:

🔹 Data Handling

pandas (pd) → For data loading, cleaning, and manipulation.

numpy (np) → For numerical operations and efficient array handling.

🔹 Natural Language Processing (NLP)

nltk (Natural Language Toolkit) → For text preprocessing.

nltk.corpus.stopwords → Removes common words (e.g., "the", "is", "and") that don’t add meaning.

nltk.stem.porter.PorterStemmer → Reduces words to their base form (e.g., "running" → "run").

string → Used to remove punctuation from text.

🔹 Feature Extraction

CountVectorizer (sklearn.feature_extraction.text) → Converts text into a bag-of-words representation.

TfidfVectorizer (sklearn.feature_extraction.text) → Converts text into TF-IDF representation (better for handling frequent vs rare words).

🔹 Machine Learning Models

Naive Bayes Classifiers (sklearn.naive_bayes)

MultinomialNB → Best for text classification.

GaussianNB → Assumes features are normally distributed.

BernoulliNB → Works well with binary features.

LogisticRegression (sklearn.linear_model) → A strong baseline classifier for binary classification.

KNeighborsClassifier (sklearn.neighbors) → Classifies based on similarity to nearest data points.

DecisionTreeClassifier (sklearn.tree) → Splits data into rules for classification.

RandomForestClassifier (sklearn.ensemble) → Ensemble of decision trees to improve accuracy.

ExtraTreesClassifier (sklearn.ensemble) → Faster and more randomized version of Random Forest.

BaggingClassifier (sklearn.ensemble) → Combines multiple models to reduce variance.

AdaBoostClassifier (sklearn.ensemble) → Boosting technique to improve weak models.

GradientBoostingClassifier (sklearn.ensemble) → Another boosting technique for higher accuracy.

SVC (sklearn.svm) → Support Vector Classifier for separating spam and ham with hyperplanes.

XGBClassifier (xgboost) → Powerful gradient boosting algorithm, often outperforming others.

🔹 Model Training and Evaluation

train_test_split (sklearn.model_selection) → Splits data into training and testing sets.

LabelEncoder (sklearn.preprocessing) → Converts labels (Spam/Ham) into numerical form.

accuracy_score, confusion_matrix, precision_score (sklearn.metrics) → Evaluation metrics to assess model performance.

🔹 Visualization

matplotlib.pyplot (plt) → Basic plotting for graphs.

seaborn (sb) → Advanced data visualization for confusion matrices and comparisons.

WordCloud → Generates word clouds to visualize most common words in spam vs. ham messages.

🔹 Others

pickle → Used to save and load trained models.

collections.Counter → For counting word frequencies.

🚀 How It Works

Load dataset → Clean text → Remove stopwords, punctuation, stemming.

Convert text into numerical features (Bag of Words or TF-IDF).

Train multiple models on the dataset.

Evaluate performance using accuracy, precision, and confusion matrix.

Visualize common spam vs. ham words with WordClouds.

📊 Results

Multiple models were trained and compared.

Best performing models achieved high accuracy and precision, making them effective for spam detection.
