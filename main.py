from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import os

# Bot Token will be taken from Render Environment Variables
BOT_TOKEN = os.environ.get("BOT_TOKEN")

async def get_file_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.video:
        file_id = update.message.video.file_id
        await update.message.reply_text(f"✅ Your Video File ID is:\n\n`{file_id}`", parse_mode="Markdown")
    else:
        await update.message.reply_text("Please send a video file to get its File ID.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.VIDEO, get_file_id))
    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
