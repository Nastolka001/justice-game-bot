bot.py
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = 8066103006:AAEwUnfhLi2O56FVx7IK9YIYTL5VBcgG3d8

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Привет, {update.effective_user.first_name}! Я ведущий игры «Цена правосудия»."
    )

async def show_rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    rules = (
        "📜 Правила игры:\n"
        "1. Цель Детективов: собрать 3 Улики на Виновном за 4 раунда.\n"
        "2. Цель Виновного: продержаться 4 раунда с <3 Улик.\n"
        "3. Раунды:\n"
        "   - Раунд 1: без добора, шантаж запрещён.\n"
        "   - Раунд 2: +3 карты, разрешён шантаж.\n"
        "   - Раунд 3: +4 карты, пул истощается.\n"
        "   - Раунд 4: финальный круг, голосование."
    )
    await update.message.reply_text(rules)

def main():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("rules", show_rules))
    application.run_polling()

if __name__ == "__main__":
    main()
