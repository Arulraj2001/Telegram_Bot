from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import os

# Read from environment variables
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_CHAT_ID"))

async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Forward any user message to the admin chat."""
    if update.message:
        await update.message.forward(chat_id=ADMIN_ID)

app = Application.builder().token(BOT_TOKEN).build()

# Forward all private messages (not commands)
app.add_handler(MessageHandler(filters.ALL & filters.ChatType.PRIVATE, forward_to_admin))

print("Bot is running...")
app.run_polling()
