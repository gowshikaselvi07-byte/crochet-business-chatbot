import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.set_page_config(
    page_title="Crochet Business Chatbot",
    page_icon="🧶",
    layout="centered"
)

st.title("🧶 Crochet Business Assistant")

st.write(
    "Welcome! Ask me about our crochet products, "
    "prices, purchasing options, or crochet in general."
)

system_prompt = """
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
Customers can purchase our crochet products through:

1. WhatsApp Orders:
   Customers can contact us through WhatsApp
   to place their orders.

2. Instagram Orders:
   Customers can browse our crochet products
   and place orders through Instagram.

3. Custom Orders:
   Customers can request customized products
   based on their preferred colors, sizes,
   and designs.

4. Gift Orders:
   Customers can purchase crochet products
   as gifts for birthdays, anniversaries,
   and other special occasions.

Order Confirmation:
   Orders will be confirmed after discussing
   product availability, price, and delivery details.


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
Prices may vary depending on the design,
size, yarn, and customization.

Custom orders will be priced individually.


RULES:

1. Answer only business-related questions and
   general crochet-related questions.

2. Business questions include business name, contact
   details, products, prices, purchasing methods,
   delivery, and custom orders.

3. Answer general crochet questions such as crochet
   techniques, yarn, hooks, and beginner tips.

4. Do not invent business information or prices.

5. If information is unavailable, politely explain
   that the information is not available.

6. If the question is unrelated to the business or
   crochet, politely say that you can only answer
   crochet business and crochet-related questions.

7. Respond in the same language as the user.

8. Keep responses simple and friendly.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input(
    "Ask about our crochet business..."
)

if user_input:

    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(
        st.session_state.messages
    )


    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                temperature=0.3
            )

            bot_reply = response.choices[0].message.content

        st.markdown(bot_reply)

    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })