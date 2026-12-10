import os
import random
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN") or os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

scores = {}

Q1 = [
    ("2x + 5 = 13، ما قيمة x؟", ["3","4","5","6"], 1),
    ("مشتقة x² هي؟", ["x","2x","x²","2"], 1),
    ("3² + 4² = ؟", ["25","12","7","49"], 0),
    ("حل x² - 9 = 0 هو؟", ["x=3 فقط","x=-3 فقط","x=3 أو x=-3","لا يوجد حل"], 2),
    ("إذا f(x)=3x-2، فما f(2)؟", ["4","6","8","2"], 0),
    ("مجموع زوايا المثلث؟", ["90°","180°","360°","270°"], 1),
    ("√16 = ؟", ["2","4","8","16"], 1),
    ("ميل المستقيم y=2x+1 هو؟", ["1","2","0","3"], 1),
    ("(x+2)² = ؟", ["x²+4","x²+4x+4","x²+2x+4","x²+2"], 1),
    ("lim x→0 sin x / x = ؟", ["0","1","∞","لا توجد"], 1),
]
Q2 = [
    ("مشتقة ln(x) هي؟", ["1/x","x","e^x","0"], 0),
    ("∫ 2x dx = ؟", ["x²+C","2x²+C","x+C","2+C"], 0),
    ("حل e^x=1 هو؟", ["x=1","x=0","x=e","لا يوجد حل"], 1),
    ("lim x→∞ (1+1/x)^x = ؟", ["1","0","e","∞"], 2),
    ("إذا z=1+i، فما |z|؟", ["1","√2","2","0"], 1),
    ("مشتقة e
