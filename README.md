# 🧶 Crochet Business Chatbot

An AI-powered chatbot designed to assist customers with crochet business-related queries using Streamlit and the Groq API.

The chatbot provides information about crochet products, pricing, purchasing options, and general crochet-related questions.

## 📌 Project Overview

The Crochet Business Chatbot is a conversational AI application that helps customers get information about a crochet business.

It uses a Large Language Model (LLM) through the Groq API to generate responses based on a predefined system prompt.

The chatbot is designed to answer business-related questions while restricting unrelated queries.

## ✨ Features

- **Business Information:** Provides business name and contact details.
- **Product Information:** Displays available crochet products.
- **Price Details:** Provides product pricing information.
- **Purchasing Options:** Explains how customers can purchase products.
- **Crochet Knowledge:** Answers general questions about crochet techniques, yarn, hooks, and beginner tips.
- **Interactive Chat Interface:** Provides a conversational interface using Streamlit.
- **Chat History:** Maintains conversation history during the current session.
- **Domain-Specific Responses:** Restricts responses to crochet business and crochet-related topics.

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- Large Language Models (LLMs)
- Python-dotenv

## 📂 Project Structure

```text
crochet-business-chatbot/
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

**Note:** The `.env` file is used for local development and should not be uploaded to GitHub.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gowshikaselvi07-byte/crochet-business-chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd crochet-business-chatbot
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project directory.

Add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💬 Example Questions

Customers can ask questions such as:

- What products are available?
- What is the price of a crochet flower?
- How can I purchase a crochet product?
- Do you accept custom orders?
- What is crochet?
- Which crochet hook is suitable for beginners?

## 🔐 Environment Variables

The application requires a Groq API key to generate AI responses.

| Variable       | Description                         |
| -------------- | ----------------------------------- |
| `GROQ_API_KEY` | API key used to access the Groq API |

Keep your API key private. Never upload your `.env` file or expose your API key in public repositories.

## 📌 Future Enhancements

- Add a product catalog with images.
- Integrate order placement functionality.
- Add customer order tracking.
- Store business information in a database.
- Implement product availability management.

## 👩‍💻 Author

Developed as an AI chatbot project using Python, Streamlit, and the Groq API.
