# HR Attrition Chatbot 🤖

An AI-powered HR Attrition Chatbot designed to help users understand employee attrition through conversational interactions and Generative AI.

## 🚀 Project Overview

The HR Attrition Chatbot allows users to interact with an AI-powered system to ask questions and receive insights related to employee attrition. It combines Generative AI with a backend API to provide responses through a user-friendly interface.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** React
- **Backend:** FastAPI
- **AI Model:** Google Gemini
- **API Communication:** REST APIs (HTTP methods)
- **AI Concepts:** Generative AI, LLMs, Prompt Engineering

## ✨ Key Features

- Interactive chatbot interface
- AI-generated responses using Google Gemini
- Backend integration using FastAPI
- REST API communication between frontend and backend
- Conversational interaction for HR-related queries

## 📂 Project Structure

```text
Chatbot-for-HR-Attrition/
│
├── frontend/
├── backend/
├── README.md
└── .gitignore
```

*Note: Update the folder structure according to your actual project.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Prachi-2507/Chatbot-for-HR-Attrition.git
cd Chatbot-for-HR-Attrition
```

### 2. Set Up Python Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never share or upload your API key to GitHub.

### 5. Run the Backend

```bash
uvicorn main:app --reload
```

### 6. Run the Frontend

Navigate to your frontend directory and run:

```bash
npm install
npm run dev
```

## 🎯 Learning Outcomes

- Understanding frontend and backend integration
- Working with REST APIs using FastAPI
- Integrating Large Language Models (LLMs)
- Building practical Generative AI applications
- Understanding prompt engineering and AI-powered conversations

