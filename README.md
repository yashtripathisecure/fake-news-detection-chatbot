# 📰 TruthCheck – AI-Powered Fake News Detection Chatbot

### AI-Assisted Misinformation Analysis....

TruthCheck is an AI-powered fake news detection chatbot designed to help users analyze news articles, headlines, and text to identify potentially misleading or false information.

The project uses Python, Machine Learning, and Natural Language Processing (NLP) to analyze submitted content and provide an informative prediction through an interactive chatbot interface.

---

## 🚀 Project Overview

The spread of misinformation on digital platforms has become a major challenge. TruthCheck aims to provide an accessible solution that helps users evaluate the credibility of news content.

Users can enter a news headline or article into the chatbot, and the system analyzes the submitted text to identify whether it appears to be:

- ✅ Real News
- ❌ Fake News
- ⚠️ Potentially Misleading (if supported by the detection logic)

---

## ✨ Key Features

- 🤖 AI-powered fake news detection chatbot.
- 🧠 Machine Learning-based text classification.
- 📝 News headline and article analysis.
- 🔍 Natural Language Processing (NLP).
- 💬 Interactive chatbot interface.
- ⚡ Fast prediction and response.
- 🌐 Web-based user interface.
- 📱 User-friendly and responsive design.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | User interface styling |
| JavaScript | Frontend interactions |
| Scikit-learn | Machine Learning |
| Pandas | Data processing |
| NLP | Text analysis |
| Hugging Face API | AI model integration, if configured |

---

## 📂 Project Structure

```text
TruthCheck/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── images/
│
├── models/
│   └── model.pkl
│
├── dataset/
│   └── news.csv
│
├── requirements.txt
│
├── .env
│
├── .gitignore
│
└── README.md
```

*Note: Adjust the structure to match your actual repository files.*

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yashtripathisecure/truthcheck.git
```

### 2. Navigate to the Project Directory

```bash
cd truthcheck
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file and add the required API credentials if your application uses an external AI service.

```env
HF_API_KEY=your_huggingface_api_key
```

Never upload your API key or `.env` file to GitHub.

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

```text
http://127.0.0.1:5000
```

---

## 🔄 How It Works

1. User opens the TruthCheck chatbot.
2. User enters a news headline or article.
3. The application receives the submitted text.
4. The backend processes the input.
5. The configured AI or Machine Learning model analyzes the content.
6. The chatbot displays the prediction or analysis result.

---

## 🎯 Project Objectives

- Develop an AI-assisted misinformation detection system.
- Apply Machine Learning and NLP to real-world problems.
- Build an interactive chatbot using Python and Flask.
- Improve awareness of online misinformation.
- Explore practical applications of Artificial Intelligence.

---

## 🔮 Future Enhancements

- Real-time news verification using trusted sources.
- Multilingual fake news detection.
- URL-based news analysis.
- Advanced transformer-based NLP models.
- Source credibility analysis.
- Improved model accuracy and explainability.
- Browser extension integration.

---

## ⚠️ Disclaimer

TruthCheck is an AI-assisted information analysis tool. Its predictions are not guaranteed to be accurate and should not be treated as definitive proof that a news article is true or false. Always verify important information through reliable and independent sources.

---

## 👨‍💻 Developer

**Yash Tripathi**

B.Tech – Computer Science Engineering  
AI/ML Enthusiast | Python Developer

- GitHub: https://github.com/yashtripathisecure
- Portfolio: https://yashtripathiportfoliofinal.netlify.app/

---

## ⭐ Support

If you find this project interesting, consider giving it a ⭐ on GitHub!

**Built with ❤️ using Python, Machine Learning, and Artificial Intelligence.**
