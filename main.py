from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from textblob import TextBlob
import os

app = FastAPI(title="My Online AI")

# -------------------------
# سرو کردن فایل‌های استاتیک (HTML, CSS, JS)
# -------------------------
# ساخت پوشه static اگر وجود نداشت
if not os.path.exists("static"):
    os.makedirs("static")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    # برای خواندن فایل index.html باید به مسیر فایل دسترسی پیدا کنیم
    # فرض بر این است که فایل index.html در کنار پوشه static قرار دارد.
    # اگر فایل در پوشه static باشد، مسیردهی متفاوت خواهد بود.
    # در اینجا، چون فایل index.html را در کنار main.py قرار میدهیم،
    # باید آن را در یک مسیر دسترسی قرار دهیم یا به شکل دیگر سرو کنیم.
    # راه حل ساده‌تر: فایل index.html را مستقیماً محتوایش را برمی‌گردانیم.
    # یا بهتر: آن را در پوشه templates قرار داده و از Jinja2 استفاده کنیم.
    # برای سادگی الان، به شکل مستقیم برمی‌گردانیم.
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Online AI</title>
        <link rel="stylesheet" href="/static/style.css">
    </head>
    <body>
        <h1>به هوش مصنوعی آنلاین من خوش آمدید!</h1>
        <div class="container">
            <div class="section">
                <h2>💬 چت‌بات</h2>
                <input type="text" id="chat-input" placeholder="پیام خود را وارد کنید...">
                <button onclick="sendMessage()">ارسال</button>
                <div id="chat-output"></div>
            </div>

            <div class="section">
                <h2>😊 تحلیل احساسات</h2>
                <input type="text" id="sentiment-input" placeholder="متن را وارد کنید...">
                <button onclick="analyzeSentiment()">تحلیل</button>
                <div id="sentiment-output"></div>
            </div>
        </div>

        <script src="/static/script.js"></script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


# مدل ورودی
class TextRequest(BaseModel):
    text: str

# -------------------------
# 🤖 چت‌بات ساده
# -------------------------
def simple_chatbot(text):
    text = text.lower()

    if "سلام" in text:
        return "سلام! خوش اومدی 😊"
    elif "حالت چطوره" in text:
        return "من خوبم! تو چطوری؟"
    elif "اسم" in text:
        return "من یک هوش مصنوعی ساده هستم 🤖"
    else:
        return "جالب بود! بیشتر توضیح بده."

@app.post("/chat")
async def chat(request: TextRequest):
    response = simple_chatbot(request.text)
    return {"response": response}

# -------------------------
# ❤️ تحلیل احساسات
# -------------------------
@app.post("/sentiment")
async def sentiment_analysis(request: TextRequest):
    analysis = TextBlob(request.text)
    polarity = analysis.sentiment.polarity

    if polarity > 0.1:  # کمی آستانه بالاتر برای مثبت قطعی
        mood = "مثبت 😊"
    elif polarity < -0.1: # کمی آستانه پایین‌تر برای منفی قطعی
        mood = "منفی 😔"
    else:
        mood = "خنثی 😐"

    return {
        "polarity": polarity,
        "sentiment": mood
    }

