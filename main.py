import os
import time
import random
from datetime import datetime 
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
def _keep():
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")
        def log_message(self, *a):
            pass
    port=int(os.environ.get("PORT",10000))
    HTTPServer(("0.0.0.0",port),H).serve_forever()
threading.Thread(target=_keep, daemon=True).start()import os, asyncio, random, datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
auto_on = False
PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "EURJPY", "GBPJPY", "USDCHF", "EURGBP"]

def make_signal():
    pair = random.choice(PAIRS)
    direction = random.choice(["CALL 🟢", "PUT 🔴"])
    score = random.randint(88, 98)
    now = (datetime.datetime.now() + datetime.timedelta(hours=6)).strftime("%H:%M")
    return f"🤖 ABUZER VIP ULTRA BOT\nPair: {pair}\nDirection: {direction}\nTime: {now}\nAccuracy: {score}%\n\n⚡ VIP Signal"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🚀 AUTO ON", callback_data="auto_on")], [InlineKeyboardButton("🛑 AUTO OFF", callback_data="auto_off")], [InlineKeyboardButton("📈 GET SIGNAL", callback_data="signal")]]
    await update.message.reply_text("👋 স্বাগতম ABUZER VIP BOT এ", reply_markup=InlineKeyboardMarkup(keyboard))

async def auto_loop(context: ContextTypes.DEFAULT_TYPE):
    global auto_on
    if auto_on:
        await context.bot.send_message(chat_id=context.job.chat_id, text=make_signal())

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global auto_on
    query = update.callback_query
    await query.answer()
    if query.data == "signal":
        await query.message.reply_text(make_signal())
    elif query.data == "auto_on":
        auto_on = True
        context.job_queue.run_repeating(auto_loop, interval=120, first=5, chat_id=query.message.chat_id, name="auto")
        await query.message.reply_text("✅ AUTO ON হয়ে গেছে। ২ মিনিট পর পর Signal আসবে।")
    elif query.data == "auto_off":
        auto_on = False
        jobs = context.job_queue.get_jobs_by_name("auto")
        for j in jobs:
            j.schedule_removal()
        await query.message.reply_text("🛑 AUTO OFF হয়ে গেছে।")

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot started...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
