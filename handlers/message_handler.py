from telegram import Update
from telegram.ext import ContextTypes
from services.ai_service import get_ai_response

WELCOME_MESSAGE = (
    "✨ به XChat خوش آمدید\n\n"
    "دستیار هوشمند شما مبتنی بر آخرین فناوری‌های پردازش زبان طبیعی.\n"
    "XChat همراه شما در پاسخ‌گویی دقیق، تحلیل ایده‌ها، نگارش متون خلاقانه و حل مسائل روزمره است.\n\n"
    "کافیست پرسش خود را به زبان طبیعی بنویسید؛\n"
    "پاسخ‌ها با در نظر گرفتن دقت، سرعت و امنیت تولید می‌شوند.\n\n"
    "برای شروع، سوالتان را تایپ کنید 👇"
)
HELP_MESSAGE = """📌 راهنمای XChat

برای استفاده از دستیار هوشمند XChat کافیست سوالتان را به صورت متن بنویسید و ارسال کنید.
پاسخ شما بر اساس آخرین فناوری‌های هوش مصنوعی تولید و ارسال خواهد شد.

دستورات موجود:
/start     شروع مجدد و خوش‌آمدگویی
/help      نمایش این راهنما
/about     درباره XChat

برای طرح پرسش جدید، مستقیم پیام بدهید."""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(WELCOME_MESSAGE)
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(HELP_MESSAGE)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text
    ai_response = get_ai_response(user_text)
    await update.message.reply_text(ai_response)



