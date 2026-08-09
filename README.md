# SMS Spam Classifier

A machine learning-based web application that classifies SMS messages as **Spam** or **Not Spam**. The application provides a simple interface where users can enter a message and receive an instant prediction.

## Live Demo

🚀 **Try the application:**  
https://spam-classifier-ypvx.onrender.com

## Overview

The SMS Spam Classifier uses machine learning techniques to identify whether a given SMS message is spam.

Users can enter a message through the web interface, and the trained classification model predicts whether the message is **Spam** or **Not Spam**.

## Features

- SMS spam detection
- Simple and user-friendly interface
- Real-time prediction
- Binary classification: **Spam / Not Spam**
- Machine learning-based text classification
- Deployed web application


## How It Works

```text
User enters an SMS message
          ↓
Text preprocessing
          ↓
Feature extraction
          ↓
Trained ML model
          ↓
Spam / Not Spam prediction
```

## Application Preview

### SMS Spam Classifier

![SMS Spam Classifier](<Screenshot/SMS Spam Classifier.png>)

The application allows users to enter an SMS message and generate a spam classification.

## Example

**Input:**

```text
Congratulations! You have won a free prize. Claim now!
```

**Prediction:**

```text
Spam
```

Another example:

**Input:**

```text
Hey, are we meeting today?
```

**Prediction:**

```text
Not Spam
```

## Tech Stack

- Python
- Machine Learning
- Natural Language Processing (NLP)
- Flask
- Scikit-learn
- HTML
- CSS

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/anshumantripathi05/Spam-Classifier.git
cd Spam-Classifier
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python app.py
```

### 4. Open in browser

```text
http://127.0.0.1:5000/
```

## Project Highlights

- Built a machine learning application for SMS spam classification.
- Integrated the trained model with a web interface.
- Implemented real-time prediction from user-provided messages.
- Deployed the application online using Render.

## Live Application

👉 [Open SMS Spam Classifier](https://spam-classifier-ypvx.onrender.com)

## Repository

👉 [GitHub Repository](https://github.com/anshumantripathi05/Spam-Classifier)