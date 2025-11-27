from database import *
import datetime


def give_daily_reward(message,user, bot):
    today = str(datetime.date.today())
    if user["user_last_daily"] == today:
        bot.send_message(message.chat.id, "❌شما امروز جایزه خود را دریافت کردید! عه چقدر میخوای مگه؟!!")
        return
    
    user["user_last_daily"] = today
    user["user_iron"] += 10000
    user["user_battery"] += 15
    user["user_diamonds"] += 1

    save_db()

    bot.send_message(
        message.chat.id,
        "🎁 **جایزه روزانه دریافت شد!**\n"
        "⚙️ آهن + 10000\n"
        "🔋 باتری + 15\n"
        "💎 الماس + 1"
    )

