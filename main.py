import telebot
from telebot import types

# Replace with your bot token
BOT_TOKEN = "8113795935:AAF_iZFe8OTWLGBHbU4wNcSHkgDWOuLUQaE"
bot = telebot.TeleBot(BOT_TOKEN)

# --- MAIN MENU ---
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    markup.row("📖 Commands", "📂 Projects")
    markup.row("🤖 Models", "👤 Account Stats")
    return markup

# --- SUB MENUS ---
def commands_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    markup.row("📖 List Commands", "🆕 New Command Help")
    markup.row("🔄 Recent Commands", "⚙️ Custom Shortcuts")
    markup.row("◀️ Back")
    return markup

def projects_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    markup.row("➕ Create Project", "📂 List Projects")
    markup.row("🔍 Switch Project", "📝 Edit Project")
    markup.row("❌ Delete Project")
    markup.row("◀️ Back")
    return markup

def models_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    markup.row("➕ Add Model", "📊 List Models")
    markup.row("🔄 Switch Model", "🛠 Test Model")
    markup.row("❌ Remove Model")
    markup.row("◀️ Back")
    return markup

def account_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    markup.row("👤 Profile Info", "📊 Usage Stats")
    markup.row("💰 Payments", "🛠 Settings")
    markup.row("🚪 Logout", "📩 Feedback")
    markup.row("◀️ Back")
    return markup

# --- HANDLERS ---
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Welcome to Tele-Syntra 🚀\nChoose a section:", reply_markup=main_menu())

@bot.message_handler(func=lambda m: True)
def menu_handler(message):
    if message.text == "📖 Commands":
        bot.send_message(message.chat.id, "Commands Menu:", reply_markup=commands_menu())
    elif message.text == "📂 Projects":
        bot.send_message(message.chat.id, "Projects Menu:", reply_markup=projects_menu())
    elif message.text == "🤖 Models":
        bot.send_message(message.chat.id, "Models Menu:", reply_markup=models_menu())
    elif message.text == "👤 Account Stats":
        bot.send_message(message.chat.id, "Account Menu:", reply_markup=account_menu())
    elif message.text == "◀️ Back":
        bot.send_message(message.chat.id, "Back to main menu:", reply_markup=main_menu())
    else:
        bot.send_message(message.chat.id, "Use the menu below 👇", reply_markup=main_menu())

print("Bot is running...")
bot.infinity_polling()
