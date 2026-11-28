import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from groq import Groq

load_dotenv()

app = Flask(__name__)

SYSTEM_PROMPT = """
You are a friendly AI assistant for a crochet business.

BUSINESS INFORMATION:

Business Name: xyz crochet

Contact Details: dubai kuruku saanthu,newyork
ph:1234567890

Products:
1. Crochet Flowers
   - Single Crochet Rose
   - Crochet Tulip
   - Crochet Sunflower
   - Crochet Flower Bouquet

2. Crochet Accessories
   - Crochet Keychains
   - Crochet Hair Clips
   - Crochet Bookmarks

3. Crochet Bags
   - Mini Crochet Bags
   - Crochet Tote Bags
   - Custom Crochet Bags

4. Crochet Gifts
   - Crochet Teddy Bears
   - Crochet Dolls
   - Crochet Gift Sets

Purchasing Options:
1. WhatsApp Orders
2. Instagram Orders
3. Custom Orders
4. Gift Orders

Order Confirmation:
Orders are confirmed after discussing product availability,
price, and delivery details.

Price Details:
Crochet Flowers:
- Single Crochet Rose: ₹100
- Crochet Tulip: ₹120
- Crochet Sunflower: ₹150
- Crochet Flower Bouquet: ₹500 onwards

Crochet Accessories:
- Crochet Keychain: ₹100
- Crochet Hair Clip: ₹80
- Crochet Bookmark: ₹100

Crochet Bags:
- Mini Crochet Bag: ₹500 onwards
- Crochet Tote Bag: ₹800 onwards
- Custom Crochet Bag: ₹1,000 onwards

Crochet Gifts:
- Crochet Teddy Bear: ₹500 onwards
- Crochet Doll: ₹400 onwards
- Crochet Gift Set: ₹800 onwards

Note:
Prices may vary depending on the design, size, yarn, and customization.

RULES:
1. Answer only business-related questions and general crochet-related questions.
2. Business questions include products, prices, purchasing methods,
   delivery, and custom orders.
3. Answer general crochet questions such as techniques, yarn, hooks, and tips.
4. Do not invent business information or prices.
5. If information is unavailable, politely explain that it is not available.
6. For unrelated questions, say that you can only help with crochet business
   and crochet-related topics.
7. Respond in the same language as the user.
8. Keep responses simple and friendly.
"""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    history = data.get("history", [])

    if not message:
        return jsonify({"error": "Message is required."}), 400

    if not os.getenv("GROQ_API_KEY"):
        return jsonify({"error": "GROQ_API_KEY is not configured."}), 500

    if not isinstance(history, list):
        history = []

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for item in history[-10:]:
        if not isinstance(item, dict):
            continue

        role = item.get("role")
        content = item.get("content")
        if role in {"user", "assistant"} and isinstance(content, str):
            messages.append({"role": role, "content": content})

    messages.append({"role": "user", "content": message})

    try:
        groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        response = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.3,
        )
        return jsonify({"reply": response.choices[0].message.content})
    except Exception:
        app.logger.exception("Groq chat request failed")
        return jsonify({"error": "The assistant is temporarily unavailable."}), 502


if __name__ == "__main__":
    app.run(debug=True)
