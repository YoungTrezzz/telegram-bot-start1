from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

# Токен берётся из переменной окружения (безопасно!)
TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Текст с эмодзи, ссылками и форматированием
    caption = """🎖 <b>Привет, новенький!</b> Ты попал сюда через шортс или TikTok?
Тогда держи самые горячие офферы прямо сейчас, чтобы начать выигрывать!

🔥 <b>Хочешь стать владельцем новенькой тачки?</b>
👉 <a href="https://lknt.pro/608d">Участвуй в розыгрыше</a> — сделай депозит от $10 и получи шанс на премиум-автомобиль!

✅ Быстрая регистрация
✅ Высокие коэффициенты
✅ Еженедельные акции и бонусы
————————————————
🐾 <b>Получи фриспины</b> в легендарном слоте <i>The Dog House</i>!
👉 <a href="https://cryptobossc.online/d58d9de11?registrationPromoCode=SHADOWCO">Забирай фриспины и выигрывай по-крупному</a>

🔐 <code>Промокод: SHADOWCO</code>

✨ <b>А ещё ты получаешь:</b>
🏆 Кешбек каждую неделю — возвращаем часть ставок
💼 Вип-программа — эксклюзивные бонусы для своих
💸 Безлимитные и моментальные выводы

📢 Что ещё ждёт тебя здесь:
🔥 Актуальные бонусы и акции
🎁 Розыгрыши техники, автомобилей и крутых призов
"""

    # Открываем картинку и отправляем с текстом
    with open("image.jpg", "rb") as photo:
        await update.message.reply_photo(
            photo=photo,
            caption=caption,
            parse_mode='HTML'  # Чтобы работали <b>, <i>, <a href>, <code>
        )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Бот запущен и слушает команды...")
    app.run_polling()

if __name__ == "__main__":
    main()