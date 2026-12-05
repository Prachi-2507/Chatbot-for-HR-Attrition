
# HR Attrition Chatbot 🤖

An AI-powered HR Attrition Chatbot built using Python, FastAPI, React, and Google Gemini. The application enables users to interact with an AI chatbot and get responses to HR-related queries.

## 🚀 Project Overview

The HR Attrition Chatbot is a Generative AI-based application designed to provide conversational assistance for HR-related queries.

It integrates a React frontend with a FastAPI backend and Google Gemini to generate intelligent, context-aware responses.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** React
- **Backend:** FastAPI
- **AI Model:** Google Gemini
- **API:** REST APIs
- **AI Concepts:** Generative AI, LLMs, Prompt Engineering

## ✨ Features

- Interactive chatbot interface
- AI-powered conversational responses
- Google Gemini API integration
- FastAPI backend integration
- REST API communication
- Real-time user interaction
- User-friendly interface

## ⚙️ How It Works

1. User enters a query through the React frontend.
2. The frontend sends an HTTP POST request to the FastAPI backend.
3. The backend processes the request and communicates with Google Gemini.
4. Gemini generates an AI-powered response.
5. The backend returns the response to the frontend.
6. The chatbot displays the response to the user.

## 📂 Project Structure

```text
Chatbot-for-HR-Attrition/
│
├── frontend/
├── backend/
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Prachi-2507/Chatbot-for-HR-Attrition.git
cd Chatbot-for-HR-Attrition
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
```

### 6. Start the Backend

```bash
uvicorn main:app --reload
```

### 7. Start the Frontend

```bash
npm install
npm run dev
```

*Note: Adjust the commands and folder paths according to your actual project structure.*

## 📚 Learning Outcomes

- Backend integration using FastAPI
- Working with REST APIs
- Integrating Large Language Models (LLMs)
- Building practical Generative AI applications
- Understanding prompt engineering
- Frontend and backend communication

## 🔮 Future Improvements

- Improve chatbot response accuracy
- Add conversation history
- Enhance user interface
- Implement additional HR analytics features

## 👩‍💻 Author

**Prachi Chauhan**

GitHub: https://github.com/Prachi-2507

## ⭐ Support

If you find this project interesting, feel free to explore the repository and share your feedback!
