import os
import csv
from datetime import datetime
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from faq import FAQ, PESAN_DEFAULT

load_dotenv()

LOG_FILE = "log_pertanyaan.csv"

def catat_pertanyaan(teks):
    sudah_ada = os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not sudah_ada:
            writer.writerow(["waktu", "pertanyaan"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), teks])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Tanyakan tentang jam buka, alamat, atau menu kami.")

async def bantuan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Kamu bisa tanya tentang: jam buka, alamat, atau menu.")

async def jawab(update: Update, context: ContextTypes.DEFAULT_TYPE):
    teks = update.message.text
    pesan = teks.lower()
    for kata_kunci, jawaban in FAQ.items():
        if kata_kunci in pesan:
            await update.message.reply_text(jawaban)
            return
    catat_pertanyaan(teks)
    await update.message.reply_text(PESAN_DEFAULT)

def main():
    token = os.environ["TELEGRAM_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("bantuan", bantuan))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, jawab))
    print("Bot berjalan...")
    app.run_polling()

if __name__ == "__main__":
    main()
