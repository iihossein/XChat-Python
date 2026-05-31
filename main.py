from telegram.ext import  ApplicationBuilder,Application, CommandHandler, MessageHandler, filters
from config import BOT_TOKEN, BALE_BASE_URL
from handlers.message_handler import start, help_command, handle_message



def main():
    app = ApplicationBuilder().token(BOT_TOKEN).base_url(BALE_BASE_URL).build()

    app.add_handler(CommandHandler("start",start))
    app.add_handler(CommandHandler("help",help_command))
    text_handler = MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    app.add_handler(text_handler)

    app.run_polling()







if __name__ == "__main__":
    main()