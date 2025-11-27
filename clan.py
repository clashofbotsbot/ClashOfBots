from venv import create
from database import *
from telebot import types
from keyboards import keyboard_first





def enter_clan(work, bot, message, user_id):
    work["clan"] = message.text
    for c in clans:
        if c["name"] == work["clan"]:
            c["join_requests"].append(user_id)
            bot.send_message(user_id, "✅درخواست شما با موفقیت به لیدر اتحاد ارسال شد. منتظر تایید باشید.", reply_markup=keyboard_first)
            keys = types.InlineKeyboardMarkup()
            keys.add(
                types.InlineKeyboardButton(text="✅تایید", callback_data=f"clan_tayeed_vorood_{user_id}"),
                types.InlineKeyboardButton(text="❌رد", callback_data=f"clan_rad_vorood_{user_id}")
            )
            bot.send_message(c["leader_id"], f"درخواست عضویت {user_id} در اتحاد {c['name']}", reply_markup=keys)
            save_clans()
            user_working.pop(user_id)
            return
    bot.send_message(user_id, "چنین اتحادی وجود ندارد دوباره امتحان کنید", reply_markup=keyboard_first)
    user_working.pop(user_id)
    return







def create_clan(message, user_id, bot):
    clan_name = message.text.strip()
    # چک می‌کنیم اسم اتحاد وجود دارد یا نه
    clan_exists = any(clan["name"] == clan_name for clan in clans)
    if clan_exists:
        bot.send_message(user_id, "❌ اتحادی با این نام قبلا ساخته شده است")
        user_working.pop(user_id)
        return
    # اگر وجود ندارد → ادامه ساخت اتحاد
    for user in db:
        if user["user_id"] == user_id:
            if user["user_diamonds"] >= 50:
                user["user_clan"] = clan_name
                user["user_diamonds"] -= 50
                clans.append({
                    "clan_id": (clans[-1]["clan_id"] + 1) if clans else 1,
                    "name": clan_name,
                    "leader_id": user_id,
                    "members": [user_id],
                    "treasury": {
                        "iron": 0,
                        "battery": 0,
                        "robot": 0,
                        "requests" : {}
                    },
                    "join_requests": []
                })
                save_db()
                save_clans()
                bot.send_message(user_id, f"✅ اتحاد {clan_name} با موفقیت ایجاد شد", reply_markup=keyboard_first)
                user_working.pop(user_id)
                return
            else:
                bot.send_message(user_id, "❌ شما الماس کافی ندارید", reply_markup=keyboard_first)
                user_working.pop(user_id)
                return
            




def clan_ehda(message, bot, work, user_id):
    try:
        amount = int(message.text)
        target_clan = next((clan for clan in clans if clan["name"] == work["clan"]), None)

        target_user = next((user for user in db if user["user_id"] == user_id))
        # for clan in clans:
        #     if clan["name"] == work["clan"]:
        #         target_clan = clan
        #         for user in db:
        #             if user["user_clan"] == clan["name"]:
        #                 target_user = user
        if work["work"] == "clan_ehda_iron":
            if target_user["user_iron"] >= amount:
                target_user["user_iron"] -= amount
                target_clan["treasury"]["iron"] += amount
                bot.send_message(user_id, f"✅مقدار {amount} آهن با موفقیت به خزانه اتحاد افزوده شد")
                for u in target_clan["members"]:
                    bot.send_message(u, f"📣کاربر {target_user['user_id']} مقدار {amount} آهن به خزانه اتحاد اهدا کرد")
                save_db()
                save_clans()
                user_working.pop(user_id)
                return
            else:
                bot.send_message(user_id, f"❌منابع کافی نیست\nآهن شما{target_user['user_iron']}", reply_markup=keyboard_first)
                user_working.pop(user_id)
                return
        
        elif work["work"] == "clan_ehda_battery":
            if target_user["user_battery"] >= amount:
                target_user["user_battery"] -= amount
                target_clan["treasury"]["battery"] += amount
                bot.send_message(user_id, f"✅مقدار {amount} باتری با موفقیت به خزانه اضافه شد")
                for u in target_clan["members"]:
                    bot.send_message(u, f"📣کاربر {user_id} تعداد {amount} باتری به خزانه اتحاد اهدا کرد")
                save_db()
                save_clans()
                user_working.pop(user_id)
                return
            else:
                bot.send_message(user_id, "❌منابع کافی ندارید", reply_markup=keyboard_first)      
                user_working.pop(user_id)
                return
        
        elif work["work"] == "clan_ehda_bot":
            if target_user["user_bots"] >= amount:
                target_user["user_bots"] -= amount
                target_clan["treasury"]["robot"] += amount
                bot.send_message(user_id, f"✅تعداد {amount} ربات با موفقیت به خزانه اهدا شد")
                for u in target_clan["members"]:
                    bot.send_message(u, f"📣کاربر {user_id} تعداد {amount} ربات به خزانه اتحاد اهدا کرد.")
                save_db()
                save_clans()
                user_working.pop(user_id)
                return
            else:
                bot.send_message(user_id, "❌منابع کافی ندارید", reply_markup=keyboard_first)
                user_working.pop(user_id)
                return

    except:
        bot.send_message(user_id, "❌مقدار معتبری وارد کنید",reply_markup=types.ReplyKeyboardMarkup().add(types.KeyboardButton("🔙 بازگشت")))






                
