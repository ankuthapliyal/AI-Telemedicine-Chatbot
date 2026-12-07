# 🏥 AI-Based Telemedicine Information Chatbot

An AI-Based Telemedicine Information Chatbot developed using Python, Flask, HTML, CSS, and Google Gemini API. The chatbot provides an interactive platform where users can ask healthcare-related questions and receive AI-generated informational responses.

## 📌 Project Overview

Telemedicine makes healthcare information more accessible through digital platforms. This project aims to provide users with an AI-powered chatbot that can answer general healthcare-related queries through a simple and user-friendly web interface.

The system uses Google Gemini API to generate responses based on user queries. Flask handles backend operations and connects the frontend with the AI service.

## 🎯 Project Objectives

- Develop an AI-powered healthcare information chatbot.
- Provide an interactive conversational interface.
- Integrate Google Gemini API for AI-generated responses.
- Build a web application using Flask.
- Make general healthcare information easily accessible.
- Create a simple and user-friendly interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Application Framework |
| Google Gemini API | AI Response Generation |
| HTML | Frontend Structure |
| CSS | Frontend Styling |

## 🤖 AI Integration

This project integrates Google Gemini API to generate AI-powered responses to user queries.

### How It Works

1. User enters a healthcare-related question.
2. The Flask backend receives the query.
3. The query is sent to Google Gemini API.
4. Gemini generates an AI-based response.
5. The response is displayed on the chatbot interface.

## ✨ Key Features

- AI-powered conversational chatbot.
- Google Gemini API integration.
- Healthcare-related information assistance.
- Interactive chatbot interface.
- Flask-based backend.
- HTML and CSS-based frontend.
- Real-time AI response generation.

## 🔄 Project Workflow

1. User opens the chatbot web application.
2. User enters a question in the chat interface.
3. Flask processes the incoming request.
4. Google Gemini API generates a response.
5. The generated response is returned to the frontend.
6. The chatbot displays the response to the user.

## 🖥️ Application Screenshots

Add your actual application screenshots in the `screenshots` folder.

### 1. Chatbot Homepage

![Chatbot Homepage](screenshots/homepage.png)

### 2. Chatbot Conversation

![Chatbot Conversation](screenshots/chatbot-conversation.png)

### 3. AI Response

![AI Response](screenshots/ai-response.png)

## 📂 Project Structure

```text
AI-Telemedicine-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│
├── screenshots/
│   ├── homepage.png
│   ├── chatbot-conversation.png
│   └── ai-response.png
│
└── .gitignore
```

*Note: This is an example folder structure. Adjust it according to your actual project files.*

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ankuthapliyal/AI-Telemedicine-Chatbot.git
```

### 2. Navigate to Project Directory

```bash
cd AI-Telemedicine-Chatbot
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Google Gemini API Key

Create a Google Gemini API key and configure it as an environment variable.

For Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

Do not upload your actual API key to GitHub.

### 7. Run the Flask Application

```bash
python app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://127.0.0.1:5000/
```

## 🔐 Security and Privacy

- Keep API keys and credentials private.
- Do not upload `.env` files containing secrets.
- Avoid entering sensitive personal or medical information.
- Protect user data and maintain privacy.

## ⚠️ Disclaimer

This chatbot is designed to provide general healthcare-related information for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.

## 🚀 Future Improvements

- Add multilingual chatbot support.
- Improve conversational context handling.
- Enhance chatbot response quality.
- Add voice-based interaction.
- Improve user interface and experience.
- Deploy the application online.

## 👨‍💻 Developer

**Madan Mohan Thapliyal**

B.Tech – Computer Science and Engineering

THDC Institute of Hydropower Engineering & Technology

GitHub: [@ankuthapliyal](https://github.com/ankuthapliyal)

---

⭐ If you find this project interesting, consider giving this repository a star!

**Developed using Python, Flask, and Google Gemini API.**
