from dotenv import load_dotenv
import sys
import os
sys.path.append(".")
from telegram.ext import ApplicationBuilder, CommandHandler
from sqlmodel import Session, select
from database import engine, AttackLog
from sqlalchemy import  func, text
load_dotenv()
MY_TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update,context):
    user = update.message.from_user.first_name
    text = (
    f"Hello {user} every command: \n"
    f"/attacks - shows count of all attacks \n"
    f"/passwords - shows all passwords that was used \n"
    f"/last - shows last attack \n"
    )
    await update.message.reply_text(text)

async def attacks(update, context):
    with Session(engine) as session:
        query  = select(func.count(AttackLog.id))
        result = session.exec(query).all()
        await update.message.reply_text(str(result))

async def passwords(update,context):
    with Session(engine) as session:
        query = select(AttackLog.password)
        result = session.exec(query).all()
        text = "\n".join([f"password: {p}"for p in result ])
        await update.message.reply_text(text)

async def last(update,context):
    with Session(engine) as session:
        query = select(AttackLog).order_by(AttackLog.timestamp.desc()).limit(1)
        result = session.exec(query).all()
        row = result[0] if result else None
        if row:
            text = f"Time:{row.timestamp.strftime('%d.%m.%Y %H:%M:%S')}\nCountry:{row.country}\nCity:{row.city}\nUser:{row.username}\nPassword:{row.password} "
            await update.message.reply_text(text)
        else:
            await update.message.reply_text("None attacks")



app = ApplicationBuilder().token(MY_TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CommandHandler("attacks",attacks))
app.add_handler(CommandHandler("passwords",passwords))
app.add_handler(CommandHandler("last",last))
if __name__ == "__main__":
    print("Bot is running")
    app.run_polling()

