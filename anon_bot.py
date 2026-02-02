from telegram import Update, Bot
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

TOKEN = '8361811497:AAEA0tiMmr99Iqy_u19PigwrqozEAiLV3Ik'
MY_ID = 7535028844

bot = Bot(token=TOKEN)

async def start(update: Update, context):
    await update.message.reply_text("Привет! Отправляй сообщения анонимно.")

async def echo(update: Update, context):
    text = update.message.text  # обычный текст
    photo_list = update.message.photo  # список фото
    caption = update.message.caption  # текст, который идёт вместе с фото

    if photo_list:
        photo = photo_list[-1]  # берём самое большое фото
        file_id = photo.file_id
        # Если есть подпись — используем её, иначе "Анонимное фото"
        final_caption = f"Анонимное сообщение: {caption}" if caption else "Анонимное фото"
        await bot.send_photo(chat_id=MY_ID, photo=file_id, caption=final_caption)

    elif text:
        msg = f"Анонимное сообщение: {text}"
        await bot.send_message(chat_id=MY_ID, text=msg)

    # Ответ пользователю
    await update.message.reply_text("Сообщение отправлено анонимно!")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT | filters.PHOTO, echo))

print("Бот запущен...")
app.run_polling()