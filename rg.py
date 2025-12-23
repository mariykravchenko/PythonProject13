import tkinter as tk
import threading
import random
import datetime
import asyncio

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Привіт! Я універсальний Telegram-бот 🤖")

async def time_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    await update.message.reply_text(f"🕒 Поточний час: {now}")

async def random_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = random.randint(1, 100)
    await update.message.reply_text(f"🎲 Випадкове число: {number}")

async def calc_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        expression = "".join(context.args)
        result = eval(expression)
        await update.message.reply_text(f"🧮 Результат: {result}")
    except:
        await update.message.reply_text("❌ Помилка. Приклад: /calc 5+3")

def run_bot(token):
    async def main():
        app = ApplicationBuilder().token(token).build()

        app.add_handler(CommandHandler("start", start))
        app.add_handler(CommandHandler("time", time_command))
        app.add_handler(CommandHandler("random", random_command))
        app.add_handler(CommandHandler("calc", calc_command))

        await app.run_polling()

    asyncio.run(main())

def start_bot():
    token = token_entry.get()
    if token:
        threading.Thread(target=run_bot, args=(token,), daemon=True).start()
        status_label.config(text="✅ Бот запущений")
    else:
        status_label.config(text="❌ Введіть токен")

root = tk.Tk()
root.title("Універсальний Telegram-бот")
root.geometry("400x250")

tk.Label(root, text="Введіть Telegram Bot Token:", font=("Arial", 11)).pack(pady=10)

token_entry = tk.Entry(root, width=45)
token_entry.pack(pady=5)

tk.Button(
    root,
    text="Запустити бота",
    font=("Arial", 11),
    command=start_bot
).pack(pady=15)

status_label = tk.Label(root, text="", font=("Arial", 10))
status_label.pack()

root.mainloop()