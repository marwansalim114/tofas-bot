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
        ("مشتقة e^x هي؟", ["e^x","x e^x","1","0"], 0),
            
    ("log(100) = ؟", ["1","2","10","100"], 1),
    ("cos(π) = ؟", ["1","0","-1","1/2"], 2),
    ("مجال f(x)=1/(x-1) هو؟", ["R","R-{1}","R-{0}","[1,∞["], 1),
    ("احتمال ظهور وجه واحد عند رمي قطعة مرتين؟", ["1/4","1/2","3/4","1"], 1),
]

def send_question(chat_id, level):
    qs = Q1 if level == "1bac" else Q2
    q, opts, ans = random.choice(qs)
    markup = InlineKeyboardMarkup()
    for i, o in enumerate(opts):
        markup.add(InlineKeyboardButton(o, callback_data=f"ans_{level}_{i}_{ans}"))
    markup.add(InlineKeyboardButton("⏭️ سؤال جديد", callback_data=f"next_{level}"))
    markup.add(InlineKeyboardButton("🏆 نتيجتي", callback_data="score"))
    bot.send_message(chat_id, f"سؤال:\n\n{q}", reply_markup=markup)

@bot.message_handler(commands=['start'])
def start(message):
    scores[message.chat.id] = [0, 0]
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📚 1ère Bac", callback_data="level_1bac"))
    markup.add(InlineKeyboardButton("📚 2ème Bac", callback_data="level_2bac"))
    markup.add(InlineKeyboardButton("❓ مساعدة", callback_data="help"))
    bot.reply_to(message, "أهلا بيك في بوت TOFAS 🎓\nاختر مستواك عشان نبدأ التدريب:", reply_markup=markup)

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message, "الأوامر:\n/start - بداية\n/train - ابدأ التدريب\n/help - المساعدة")

@bot.message_handler(commands=['train'])
def train(message):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📚 1ère Bac", callback_data="level_1bac"))
    markup.add(InlineKeyboardButton("📚 2ème Bac", callback_data="level_2bac"))
    bot.reply_to(message, "اختر مستواك:", reply_markup=markup)

@bot.callback_query_handler(func=lambda c: True)
def callback(call):
    data = call.data
    chat_id = call.message.chat.id
    if data == "help":
        bot.send_message(chat_id, "اكتب /start عشان تختار مستواك وتبدأ 📚")
    elif data == "score":
        s, t = scores.get(chat_id, [0, 0])
        bot.send_message(chat_id, f"نتيجتك 🏆\nصح: {s} من {t}")
    elif data.startswith("level_"):
        level = data.split("_")[1]
        scores[chat_id] = [0, 0]
        send_question(chat_id, level)
    elif data.startswith("next_"):
        level = data.split("_")[1]
        send_question(chat_id, level)
    elif data.startswith("ans_"):
        _, level, chosen, correct = data.split("_")
        chosen = int(chosen); correct = int(correct)
        s, t = scores.get(chat_id, [0, 0])
        t += 1
        if chosen == correct:
            s += 1
            txt = "صح ✅ أحسنت!"
        else:
            txt = "غلط ❌ حاول تاني!"
        scores[chat_id] = [s, t]
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("⏭️ السؤال اللي بعده", callback_data=f"next_{level}"))
        markup.add(InlineKeyboardButton("🏆 نتيجتي", callback_data="score"))
        bot.send_message(chat_id, txt, reply_markup=markup)
    bot.answer_callback_query(call.id)

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
