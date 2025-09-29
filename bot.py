from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# Replace with your values
BOT_TOKEN = "8205774550:AAHAv9hcwCXw8jv-yFgcGZnpt6CfxmQqibY"
ADMIN_ID = 1407281030   # your Telegram user ID

async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Forward any user message to the admin chat."""
    if update.message:
        await update.message.forward(chat_id=ADMIN_ID)

app = Application.builder().token(BOT_TOKEN).build()

# Forward all private messages (not commands)
app.add_handler(MessageHandler(filters.ALL & filters.ChatType.PRIVATE, forward_to_admin))

print("Bot is running...")
app.run_polling()
