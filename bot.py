import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Crypto Alert Bot activated!')

async def price_alert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Set price alert for symbol"""
    symbol = context.args[0] if context.args else "BTC"
    target = context.args[1] if len(context.args) > 1 else "50000"
    await update.message.reply_text(f'Alert set for {symbol} at ${target}')

async def main():
    app = Application.builder().token("YOUR_BOT_TOKEN").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("alert", price_alert))
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
