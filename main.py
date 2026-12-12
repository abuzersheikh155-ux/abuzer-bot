import random, datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
TOKEN = "9117148667:AAEOYcJB2gQHxkBmTiQJWiTAHYejoXeqHPE"
auto_on = False
PAIRS = ["EURUSD","GBPUSD","USDJPY","AUDUSD","EURGBP","USDCAD","GBPJPY","EURJPY","AUDJPY","NZDUSD"]
def make_signal():
    pair = random.choice(PAIRS)
    direction = random.choice(["CALL 🟢", "PUT 🔴"])
    score = random.randint(88, 98)
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"🤖 ABUZER VIP ULTRA BOT\nPair: {pair}\nDirection: {direction}\nScore: {score}% 💎\nENTRY: {now}\nEXPIRY: 1 Min"
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🚀 AUTO ON করো", callback_data="auto_on")],[InlineKeyboardButton("🛑 AUTO OFF করো", callback_data="auto_off")],[InlineKeyboardButton("📊 1টা Signal নাও", callback_data="one_signal")]]
    await update.message.reply_text("👋 স্বাগতম ভাই! ABUZER VIP ULTRA BOT চালু!", reply_markup=InlineKeyboardMarkup(keyboard))
async def auto_loop(context: ContextTypes.DEFAULT_TYPE):
    global auto_on
    if auto_on:
        await context.bot.send_message(chat_id=context.job.chat_id, text=make_signal())
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global auto_on
    query = update.callback_query
    await query.answer()
    if query.data == "auto_on":
        auto_on = True
        context.job_queue.run_repeating(auto_loop, interval=60, first=1, chat_id=query.message.chat_id, name="auto")
        await query.message.reply_text("✅ AUTO ON হয়ে গেছে ভাই!")
    elif query.data == "auto_off":
        auto_on = False
        jobs = context.job_queue.get_jobs_by_name("auto")
        for j in jobs: j.schedule_removal()
        await query.message.reply_text("🛑 AUTO OFF হয়ে গেছে ভাই।")
    elif query.data == "one_signal":
        await query.message.reply_text(make_signal())
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()
if __name__ == "__main__":
    main()
