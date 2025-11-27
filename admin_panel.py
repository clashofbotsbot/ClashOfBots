from telebot import *
from database import *
from keyboards import *

def admin_panel(message, admin_working, bot):
    admin_id = message.chat.id

    if message.text == "🔙 بازگشت":
        if admin_id in admin_working:
            admin_working.pop(admin_id)
        bot.send_message(admin_id, f"ادمین {message.chat.id} خوش آمدید!", reply_markup=keyboard_admin)

    # بررسی اینکه آیا ادمین در حال کاری است
    if admin_id in admin_working:
        work = admin_working[admin_id]

        if work["work"] == "get_user":

                for u in db:
                    if u["user_id"] == int(message.text):
                        bot.send_message(
                            chat_id=admin_id,
                            text=(
                                f"👤مشخصات کاربر:\n"
                                f"🆔id: {u['user_id']}\n"
                                f"🤖ربات: {u['user_bots']}\n"
                                f"⚙️آهن: {u['user_iron']}\n"
                                f"🔋باتری: {u['user_battery']}\n"
                                f"💎الماس: {u['user_diamonds']}\n"
                                f"🏆کاپ: {u['user_cup']}\n"
                            )
                        )
                        admin_working.pop(admin_id)
                        return
                bot.send_message(admin_id,"این کاربر وجود ندارد")
                admin_working.pop(admin_id)
                return
                    
        
        elif work["work"] == "messsage_to_all":
            for u in db:
                try:
                    bot.send_message(u["user_id"], f"📣پیغام از طرف مدیریت: {message.text}")
                except:
                    pass
            bot.send_message(admin_id, "✅پیام شما به تمامی کاربران ارسال شد.")
            admin_working.pop(admin_id)
            return
        elif work["work"] == "cup_nesf":
            if message.text == "1":
                for u in db:
                    u["user_cup"] = int(u["user_cup"] / 2)
                    try:
                        bot.send_message(u["user_id"], f"🏆کاپ همگانی توسط ادمین {admin_id} نصف شد")
                    except:
                        pass
                save_db()
            admin_working.pop(admin_id)
            return
        
        if work["work"] == "ehda_iron_all" and work["step"] == 1:
            try:
                amount = int(message.text)
                bot.send_message(admin_id, f"✅ {amount} آهن به همه کاربران اهدا شد!")
                for u in db:
                    u["user_iron"] += amount
                    try:
                        bot.send_message(u['user_id'], f"📣از طرف مدیریت تعداد {amount} ⚙️آهن به تمامی کاربران ارسال شد")
                    except:
                        pass
                save_db()
                admin_working.pop(admin_id)
            except:
                bot.send_message(admin_id, "❌ لطفاً یک عدد معتبر وارد کنید.")
            return
        elif work["work"] == "ehda_battery_all" and work["step"] == 1:
            try:
                amount = int(message.text)
                bot.send_message(admin_id, f"✅مقدار {amount} باتری به تمامی کاربران ارسال شد")
                for u in db:
                    u["user_battery"] += amount
                    try:
                        bot.send_message(u['user_id'], f"📣از طرف مدیریت تعداد {amount} 🔋باتری به تمامی کاربران ارسال شد")
                    except:
                        pass
                save_db()
                admin_working.pop(admin_id)
            except:
                bot.send_message(admin_id, "❌ لطفاً یک عدد معتبر وارد کنید.")
            return
        elif work["work"] == "ehda_bot_all" and work["step"] == 1:
            try:
                amount = int(message.text)
                bot.send_message(admin_id, f"✅مقدار {amount} ربات به تمامی کاربران ارسال شد")
                for u in db:
                    u["user_bots"] += amount
                    try:
                        bot.send_message(u['user_id'], f"📣از طرف مدیریت تعداد {amount} 🤖ربات به تمامی کاربران ارسال شد")
                    except:
                        pass
                save_db()
                admin_working.pop(admin_id)
            except:
                bot.send_message(admin_id, "❌ لطفاً یک عدد معتبر وارد کنید.")
            return
        elif work["work"] == "kasr_iron_all" and work["step"] == 1:
            try:
                amount = int(message.text)
                bot.send_message(admin_id, f"⛔مقدار {amount} آهن از تمامی کاربران کسر شد.")
                for u in db:
                    u["user_iron"] -= amount
                    try:
                        bot.send_message(u['user_id'], f"📣به دستور مدیریت تعداد {amount} آهن از تمامی کاربران کسر شد")
                    except:
                        pass
                save_db()
                admin_working.pop(admin_id)
            except:
                bot.send_message(admin_id, "❌ لطفاً یک عدد معتبر وارد کنید.")
            return
        elif work["work"] == "kasr_battery_all" and work["step"] == 1:
            try:
                amount = int(message.text)
                bot.send_message(admin_id, f"⛔مقدار {amount} باتری از تمامی کاربران کسر شد.")
                for u in db:
                    u["user_battery"] -= amount
                    try:
                        bot.send_message(u['user_id'], f"📣به دستور مدیریت تعداد {amount} باتری از تمامی کاربران کسر شد")
                    except:
                        pass
                save_db()
                admin_working.pop(admin_id)
            except:
                bot.send_message(admin_id, "❌ لطفاً یک عدد معتبر وارد کنید.")
            return
        elif work["work"] == "kasr_bot_all" and work["step"] == 1:
            try:
                amount = int(message.text)
                bot.send_message(admin_id, f"⛔مقدار {amount} ربات از تمامی کاربران کسر شد.")
                for u in db:
                    u["user_bots"] -= amount
                    try:
                        bot.send_message(u['user_id'], f"📣به دستور مدیریت تعداد {amount} ربات از تمامی کاربران کسر شد")
                    except:
                        pass
                save_db()
                admin_working.pop(admin_id)
            except:
                bot.send_message(admin_id, "❌ لطفاً یک عدد معتبر وارد کنید.")
            return
        
        elif work["work"] == "get_clan_info":
            clan_name = message.text
            clan = next((c for c in clans if c["name"] == clan_name),None)
            if not clan:
                bot.send_message(admin_id, "❌چنین اتحادی وجود ندارد")
                admin_working.pop(admin_id)
                return
            aza = ""
            for u in clan['members']:
                aza += f"👤 {u}\n\n"
            bot.send_message(
                admin_id,
                f"🏰نام اتحاد: {clan['name']}\n"
                f"🆔ID: {clan['clan_id']}\n"
                f"👑leader: {clan['leader_id']}\n\n"
                f"📊آمار خزانه:\n\n"
                f"⚙️آهن: {clan['treasury']['iron']}\n"
                f"🔋باتری: {clan['treasury']['battery']}\n"
                f"🤖ربات: {clan['treasury']['robot']}\n\n"
                f"👤اعضا: \n\n"
                f"{aza}"

            )
            admin_working.pop(admin_id)
            return



        # مرحله 1 دریافت آیدی کاربر
        if work["step"] == 1:
            try:
                work["target_id"] = int(message.text)
                work["step"] = 2
                bot.send_message(admin_id, "مقدار مورد نظر را وارد کنید:")
            except:
                bot.send_message(admin_id,"❌لطفا مقدار معبتر وارد کنید")
            return
        elif work["step"] == 2:
            try:
                amount = int(message.text)
                target_user = next((u for u in db if u["user_id"] == work["target_id"]), None)
                if target_user == None:
                    bot.send_message(admin_id, "❌ کاربر یافت نشد.")
                    admin_working.pop(admin_id)
                    return
                if work["work"] == "ehda_cup":
                    target_user["user_cup"] += amount
                    try:
                        bot.send_message(admin_id, f"✅ {amount} کاپ به کاربر {target_user['user_id']} اهدا شد!")
                        bot.send_message(target_user['user_id'], f"✅از طرف مدیریت به شما مقدار {amount} کاپ اهدا شد!")
                    except:
                        pass
                elif work["work"] == "kasr_cup":
                    target_user["user_cup"] -= amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق\n⛔تعداد {amount} کاپ از کاربر {target_user['user_id']} کم شد.")
                        bot.send_message(target_user["user_id"], f"📢تعداد {amount} کاپ از شما کسر شد.")
                    except:
                        pass
                elif work["work"] == "ehda_diamond":
                    target_user["user_diamonds"] += amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق!\n✔️تعداد {amount} الماس به کاربر {target_user['user_id']}")
                        bot.send_message(target_user["user_id"], f"از طرف مدیریت تعداد {amount} الماس به شما اهدا شد✅")
                    except:
                        pass
                elif work["work"] == "ehda_iron":
                    target_user["user_iron"] += amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق!\nتعداد {amount} آهن به کاربر {target_user['user_id']} اهدا شد")
                        bot.send_message(target_user["user_id"], f"✅از طرف مدیریت تعداد {amount} ⚙️آهن به شما اهدا شد.")
                    except:
                        pass
                elif work["work"] == "ehda_battery":
                    target_user["user_battery"] += amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق!\nتعداد {amount} باتری به کاربر {target_user['user_id']} اهدا شد")
                        bot.send_message(target_user["user_id"], f"✅از طرف مدیریت تعداد {amount} 🔋باتری به شما ارسال شد")
                    except:
                        pass
                elif work["work"] == "ehda_bot":
                    target_user["user_bots"] += amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق!\nتعداد {amount} ربات به کار بر {target_user['user_id']} اهدا شد.")
                        bot.send_message(target_user["user_id"], f"✅از طرف مدیریت تعداد {amount} 🤖ربات به شما ارسال شد")
                    except:
                        pass
                elif work["work"] == "kasr_iron":
                    target_user["user_iron"] -= amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق!\n⛔تعداد {amount} آهن از کاربر {target_user['user_id']} کسر شد")
                        bot.send_message(target_user["user_id"], f"⛔از طرف مدیریت تعداد {amount} ⚙️آهن از شما کسر شد!")
                    except:
                        pass
                elif work["work"] == "kasr_battery":
                    target_user["user_battery"] -= amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق!\n⛔تعداد {amount} باتری از کاربر {target_user['user_id']} کسر شد")
                        bot.send_message(target_user["user_id"], f"⛔تعداد {amount} 🔋باتری از طرف مدیریت از شما کسر شد")
                    except:
                        pass
                elif work["work"] == "kasr_bot":
                    target_user["user_bots"] -= amount
                    try:
                        bot.send_message(admin_id, f"✅عملیات موفق!\n⛔تعداد {amount} ربات از کاربر {target_user['user_id']} کسر شد")
                        bot.send_message(target_user["user_id"], f"⛔از طرف مدیریت تعداد {amount} 🤖ربات از شما کسر شد!")
                    except:
                        pass

                save_db()
                admin_working.pop(admin_id)
            except Exception as e:
                    bot.send_message(admin_id, "❌ لطفاً یک عدد معتبر وارد کنید.")
                    print(e)
            return


    if message.text == "🎁منابع همگانی":
        keyboard = types.ReplyKeyboardMarkup()
        keyboard.add(
            types.KeyboardButton("⚙️اهدای آهن همگانی"),
            types.KeyboardButton("🔋اهدای باتری همگانی"),
            types.KeyboardButton("🤖اهدای ربات همگانی"),
            types.KeyboardButton("🔙 بازگشت")
        )
        bot.send_message(message.chat.id, "انتخاب کنید:", reply_markup=keyboard)
    
    elif message.text == "❌کسر منابع همگانی":
        keyboard = types.ReplyKeyboardMarkup()
        keyboard.add(
            types.KeyboardButton("⚙️کسر آهن همگانی"),
            types.KeyboardButton("🔋کسر باتری همگانی"),
            types.KeyboardButton("🤖کسر ربات همگانی"),
            types.KeyboardButton("🔙 بازگشت")
        )
        bot.send_message(message.chat.id, "انتخاب کنید", reply_markup=keyboard)
    elif message.text == "⚙️اهدا منابع تکی🔋":
        keyboard = types.ReplyKeyboardMarkup()
        keyboard.add(
            types.KeyboardButton("⚙️اهدای آهن"),
            types.KeyboardButton("🔋اهدای باتری"),
            types.KeyboardButton("🤖اهدای ربات"),
            types.KeyboardButton("🔙 بازگشت")
        )
        bot.send_message(message.chat.id, "انتخاب کنید", reply_markup=keyboard)
    
    elif message.text == "❌⚙️کسر منابع تکی🔋":
        keyboard = types.ReplyKeyboardMarkup()
        keyboard.add(
            types.KeyboardButton("⚙️کسر آهن"),
            types.KeyboardButton("🔋کسر باتری"),
            types.KeyboardButton("🤖کسر ربات"),
            types.KeyboardButton("🔙 بازگشت")
        )
        bot.send_message(message.chat.id, "انتخاب کنید", reply_markup=keyboard)

    elif message.text == "🏆اهدای جام":
        admin_working[admin_id] = {"work": "ehda_cup", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی کاربر مورد نظر را وارد کنید:")
    elif message.text == "❌🏆کسر جام":
        admin_working[admin_id] = {"work": "kasr_cup", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی کاربر مورد نظر را وارد کنید:")
    elif message.text == "💎اهدای الماس":
        admin_working[admin_id] = {"work": "ehda_diamond", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی عددی کاربر مورد نظر را وارد کنید:")
    elif message.text == "⚙️اهدای آهن":
        admin_working[admin_id] = {"work": "ehda_iron", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی عددی کاربر مورد نظر را وارد کنید:")
    elif message.text == "🔋اهدای باتری":
        admin_working[admin_id] = {"work": "ehda_battery", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی عددی کاربر مورد نظر را وارد کنید:")
    elif message.text == "🤖اهدای ربات":
        admin_working[admin_id] = {"work": "ehda_bot", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی عددی کاربر مورد نظر را وارد کنید")
    elif message.text == "⚙️کسر آهن":
        admin_working[admin_id] = {"work": "kasr_iron", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی عددی کاربر مورد نظر را وارد کنید:")
    elif message.text == "🔋کسر باتری":
        admin_working[admin_id] = {"work": "kasr_battery", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی عددی کاربر مورد نظر را وارد کنید:")
    elif message.text == "🤖کسر ربات":
        admin_working[admin_id] = {"work": "kasr_bot", "step": 1, "target_id": None, "amount": None}
        bot.send_message(admin_id, "آیدی عددی کاربر مورد نظر را وارد کنید:")
    elif message.text == "⚙️اهدای آهن همگانی":
        admin_working[admin_id] = {"work": "ehda_iron_all", "step": 1, "amount": None}
        bot.send_message(admin_id, "مقدار آهن همگانی را وارد کنید:")
    elif message.text == "🔋اهدای باتری همگانی":
        admin_working[admin_id] = {"work": "ehda_battery_all", "step": 1, "amount": None}
        bot.send_message(admin_id, "مقدار باتری همگانی را وارد کنید:")
    elif message.text == "🤖اهدای ربات همگانی":
        admin_working[admin_id] = {"work": "ehda_bot_all", "step": 1, "amount": None}
        bot.send_message(admin_id, "مقدار ربات همگانی را وارد کنید:")
    elif message.text == "⚙️کسر آهن همگانی":
        admin_working[admin_id] = {"work": "kasr_iron_all", "step": 1, "amount": None}
        bot.send_message(admin_id, "مقدار کسر آهن همگانی را وارد کنید:")
    elif message.text == "🔋کسر باتری همگانی":
        admin_working[admin_id] = {"work": "kasr_battery_all", "step": 1, "amount": None}
        bot.send_message(admin_id, "مقدار کسر باتری همگانی را وارد کنید:")
    elif message.text == "🤖کسر ربات همگانی":
        admin_working[admin_id] = {"work": "kasr_bot_all", "step": 1, "amount": None}
        bot.send_message(admin_id, "مقدار کسر ربات همگانی را وارد کنید:")
    elif message.text == "👤مشخصات کاربر":
        admin_working[admin_id] = {"work": "get_user", "step": 1, "target_id": None}
        bot.send_message(admin_id, "آیدی کاربر را وارد نمایید:")
    elif message.text == "🗣️پیام همگانی":
        admin_working[admin_id] = {"work": "messsage_to_all", "step": 1}
        bot.send_message(admin_id,"پیغام خود را وارد کنید:")
    elif message.text == "🏆⛏️ نصف کردن جام همگانی":
        admin_working[admin_id] = {"work": "cup_nesf", "step":1}
        bot.send_message(admin_id, "آیا اطمینان دارید؟ اگر آری 1 را ارسال کنید")
    elif message.text == "📃لیست اتحاد ها🏰":
        text = ""
        for clan in clans:
            text += (
                f"🏰نام اتحاد : {clan['name']}\n"
                f"🆔ID: {clan['clan_id']}\n"
                f"👑لیدر: {clan['leader_id']}\n\n\n"
            )
        bot.send_message(admin_id, text)
    elif message.text == "🏰مشخصات اتحاد":
        admin_working[admin_id] = {"work": "get_clan_info"}
        bot.send_message(admin_id, "نام اتحاد را وارد کنید")
