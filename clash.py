try:


    import os
    from telebot import * 
    import datetime
    from database import *
    from admin_panel import admin_panel
    from attack import *
    from keyboards import *
    from clan import *
    from more_options import give_daily_reward
    import flask
    from flask import request
    from dotenv import load_dotenv

    load_dotenv()
    TOKEN = os.getenv('TOKEN')

    bot = TeleBot(TOKEN, threaded=False)
    app = flask.Flask(__name__)


    db_loaded = False
    clans_loaded = False

    #def ensure_db_loaded():
    #    global db_loaded
    #    if not db_loaded:
    #        load_db()
    #        db_loaded = True

    #def ensure_clans_loaded():
    #    global clans_loaded
    #    if not clans_loaded:
    #        load_clans()
    #        clans_loaded = True





    def reset():
        for user in db:
            user["user_iron"] = 10000
            user["user_battery"] = 10
            user["user_bots"] = 1000
            user["user_diamonds"] = 0
            user["user_cup"] = 0
            user["user_last_daily"] = ""
            save_db()







    def user_work_handler(message):
        user_id = message.chat.id
        work = user_working[user_id]

        if work["work"] == "vorood_clan":
            # تابع مکانیزم ورود به اتحاد
            enter_clan(work,bot,message, user_id)

        elif work["work"] == "create_clan":
            # create a clan function
            create_clan(message, user_id, bot)
        elif work["work"].startswith("clan_ehda"):
            clan_ehda(message, bot, work, user_id)

        elif work["work"].startswith("clan_bardasht"):
            try:
                amount = int(message.text)
                target_clan = None
                target_user = None
                for clan in clans:
                    if clan["name"] == work["clan"]:
                        target_clan = clan
                        for user in db:
                            if user["user_clan"] == clan["name"]:
                                target_user = user
                if work["work"] == "clan_bardasht_iron":
                    resource = "iron"
                elif work["work"] == "clan_bardasht_battery":
                    resource = "battery"
                elif work["work"] == "clan_bardasht_bot":
                    resource = "robot"

                if target_clan["treasury"][resource] < amount:
                    bot.send_message(user_id, "❌مقدار درخواست بیش از منابع خزانه است")
                    user_working.pop(user_id)
                    return

                keys = types.InlineKeyboardMarkup(row_width=2)
                keys.add(
                    types.InlineKeyboardButton("✅تایید", callback_data=f"clan_tayeed_bardasht{resource}_{user_id}_ {amount}"),
                    types.InlineKeyboardButton("❌رد", callback_data=f"clan_rad_bardasht{user_id}")
                )

                sent_message = bot.send_message(target_clan["leader_id"],
                    f"📥 درخواست برداشت از خزانه:\n\n"
                    f"👤 کاربر: {user_id}\n"
                    f"📦 نوع: {resource}\n"
                    f"🔢 مقدار: {amount}\n\n"
                    f"لطفاً تصمیم بگیر:",
                    reply_markup=keys
                     )
                target_clan["treasury"]["requests"][user_id] = sent_message.message_id
                save_clans()
                bot.send_message(user_id, "✅درخواست شما برای لیدر ارسال شد")
                user_working.pop(user_id)
                return



            except:
                bot.send_message(user_id, "❌مقدار معتبری وارد کنید" ,reply_markup=types.ReplyKeyboardMarkup    (resize_keyboard=True).add(types.KeyboardButton("🔙 بازگشت")) )

        elif work["work"] == "delete_member_from_clan":
            try:
                member_id = int(message.text)
                member = next((user for user in db if user["user_id"] == member_id),None)
                clan = next((clan for clan in clans if clan["name"] == work["clan"]),None)
                if member_id not in clan["members"] or member == None:
                    bot.send_message(user_id, "❌کاربر یافت نشد")
                    user_working.pop(user_id)
                    return
                if member_id == user_id:
                    bot.send_message(user_id, "❌خطا در انجام عملیات. شما نمیتوانید خودتان را اخراج کنید")
                    user_working.pop(user_id)
                    return
                clan["members"].remove(member_id)
                member["user_clan"] = None
                save_db()
                save_clans()
                bot.send_message(user_id, f"کاربر {member_id} با موفقیت از اتحاد اخراج شد")
                bot.send_message(member_id, f"❌شما به دستور {user_id} از اتحاد اخراج شدید!!")
                for u in clan["members"]:
                    bot.send_message(u, f"📣کاربر {member_id} از اتحاد اخراج شد")
                user_working.pop(user_id)
                return

            except:
                bot.send_message(user_id, "❌آیدی نا معتبر است" ,reply_markup=types.ReplyKeyboardMarkup (resize_keyboard=True).add(types.KeyboardButton("🔙 بازگشت")) )

        elif work["work"] == "delete_clan":
            clan = next((clan for clan in clans if clan["name"] == work["clan"]),None)
            user = next((u for u in db if u["user_id"] == user_id), None)
            if message.text == "1":
                for u in clan["members"]:
                    bot.send_message(u, "📣❌❌اتحاد شما حذف شد!!")
                clans.remove(clan)
                user["user_clan"] = None
                save_db()
                save_clans()
                bot.send_message(user_id, f"✅عملیات موفق\n\n🏰اتحاد {work['clan']} با موفقیت حذف شد!")
                user_working.pop(user_id)
                return
            bot.send_message(user_id, "❌عملیات حذف اتحاد رد شد")
            user_working.pop(user_id)
            return

        elif work["work"] == "entegham":
            try:
                user_hadaf_id = int(message.text)
                user_hadaf = next((user for user in db if user["user_id"] == user_hadaf_id), None)
                if not user_hadaf:
                    bot.send_message(user_id, "❌کاربر پیدا نشد")
                    return
                if user_hadaf_id == user_id:
                    bot.send_message(user_id, "❌شما نمیتوانید به خودتان حمله کنید")
                    return
                clan_user_hadaf = user_hadaf["user_clan"] if user_hadaf["user_clan"] else ""
                keyboard = types.InlineKeyboardMarkup()
                btn_attak = types.InlineKeyboardButton("🗡️انتقام🗡️", callback_data=f"attack_{user_hadaf['user_id']}")
                keyboard.add(btn_attak)
                bot.send_message(message.chat.id, f"کاربر هدف: {user_hadaf['user_id']}\n🤖تعداد ربات: مخفی\n⚙️تعداد اهن:    {user_hadaf['user_iron']}\n🔋تعداد باتری: {user_hadaf['user_battery']}\n🏰اتحاد: {clan_user_hadaf}" ,   reply_markup=keyboard)
                user_working.pop(user_id)
                return

            except:
                bot.send_message(user_id, "❌آیدی معتبر وارد کنید")
                return



    @bot.message_handler(commands=['start', 'panel'])
    def start(message):
         if message.text == '/panel' and message.chat.id in admins:
            bot.send_message(message.chat.id, f"ادمین {message.chat.id} خوش آمدید!", reply_markup=keyboard_admin)
            admin_mode[message.chat.id] = True
            admin_panel(message, admin_working, bot)
            return
         try:
             createUser(message.chat.id)
             bot.send_message(message.chat.id, f"🎉به جنگ ربات ها خوش آمدید" , reply_markup=keyboard_first)
         except Exception as e:
            print(e)
            return
        #print("🚨 /start received from:", message.chat.id)




    @bot.message_handler(func=lambda m:True)
    def handle(message):
        member = bot.get_chat_member(-1003314719966, message.chat.id)
        if member.status in ["left", "kicked"]:
            bot.send_message(
                message.chat.id,
                text="📣برای استفاده از ربات باید در کانال اطلاع رسانی ربات عضو شوید",
                reply_markup=types.InlineKeyboardMarkup().add(
                    types.InlineKeyboardButton("عضویت در کانال", url="https://t.me/clashofbots_official"),
                    types.InlineKeyboardButton("عضویت در گروه چت", url="https://t.me/clashofbotschat")
                )
            )
            return




        if message.chat.id in admins and message.text == "خروج از پنل":
            admin_mode[message.chat.id] = False
            bot.send_message(message.chat.id, "از پنل ادمین خارج شدید.", reply_markup=keyboard_first)
            return

        if message.chat.id in admin_mode and admin_mode[message.chat.id] == True:
            admin_panel(message, admin_working, bot)
            return

        user = next((u for u in db if u['user_id'] == message.chat.id),None)
        if not user:
            return
        user_id = message.chat.id

        if message.text == "🔙 بازگشت":
            if user_id in pending_create_bot:
                del pending_create_bot[user_id]
            if user_id in user_working:
                del user_working[user_id]
            # برگرداندن کیبورد اصلی

            bot.send_message(message.chat.id, "💎سیزن یک💎", reply_markup=keyboard_first)
            return

        if user_id in user_working:
            user_work_handler(message)
            return

            # --- اگر در حالت ساخت ربات باشیم ---
        if message.chat.id in pending_create_bot:
            # اگر عدد وارد کرد
            try:
                tedad = int(message.text)
                cost = tedad * 50

                if tedad <= 0:
                    bot.send_message(message.chat.id, "❌ عدد معتبر وارد کنید.")
                    return

                if user["user_iron"] < cost:
                    bot.send_message(message.chat.id, f"⚠️ آهن کافی ندارید!\nنیاز دارید: {cost} ⚙️")
                    return

                user["user_iron"] -= cost
                user["user_bots"] += tedad
                save_db()

                bot.send_message(
                    message.chat.id,
                    f"🤖 {tedad} ربات ساخته شد!\n⚙️ آهن باقی‌مانده: {user['user_iron']}"
                )

            except:
                bot.send_message(message.chat.id, "❌ لطفاً فقط عدد وارد کنید.")

            return
        if message.text == "🏆برترین ها🏆":

            # مرتب‌سازی کاربران بر اساس کاپ (نزولی)
            sorted_users = sorted(db, key=lambda x: x.get("user_cup", 0), reverse=True)

            top_10 = sorted_users[:10]

            if not top_10:
                bot.send_message(message.chat.id, "هیچ کاربری در لیست رتبه‌بندی وجود ندارد.")
                return

            msg = "🏆 لیست برترین‌ها:\n"

            medals = ["🥇", "🥈", "🥉"]  # طلا - نقره - برنز

            for index, user_data in enumerate(top_10):
                medal = medals[index] if index < 3 else f"{index+1}️⃣"

                msg += (
                    f"\n{medal} رتبه {index+1}"
                    f"\n👤 کاربر: {user_data['user_id']}"
                    f"\n🏆 کاپ: {user_data['user_cup']}\n"
                )

            bot.send_message(message.chat.id, msg)

        if message.text == "🤺حمله":
            attack_handler(message, bot)


        if message.text == "☠️انتقام":
            entegham(message, bot)

        if message.text == "🤖ربات ها":

            keyboard = types.InlineKeyboardMarkup()
            btn_create_bot_with_number = types.InlineKeyboardButton("⛏️ساخت دستی", callback_data="create_bot_number")
            keyboard.add(btn_create_bot_with_number)
            bot.send_message(message.chat.id, f"نرخ تولید ربات: هر 🤖ربات 50⚙️آهن\n🤖ربات شما: {user['user_bots']}  \n⚙️آهن های شما: {user['user_iron']}\nباقی مانده ایجاد: {int(user['user_iron']/50)}", reply_markup=keyboard)

        if message.text == "⛏️استخراج":
            bot.send_message(user_id, f"⚙️آهن های شما: {user['user_iron']}\nبخش استخراج دردسترس نیست!")


        if message.text == "⚙️منابع":
             bot.send_message(message.chat.id, f"منابع شما:\n⚙️ تعداد آهن: {user['user_iron']}\n🔋تعداد باتری: {user    ['user_battery']}")

        if message.text == "🏰اتحاد":
            if user["user_clan"] == None:
                keyboard = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
                keyboard.add(
                    types.KeyboardButton("🏰وارد شدن به اتحاد"),
                    types.KeyboardButton("🏰ساخت یک اتحاد"),
                    types.KeyboardButton("🔙 بازگشت")
                )
                bot.send_message(user_id, "یک گزینه رو انتخاب کن", reply_markup=keyboard)
                return
            keyboard = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
            keyboard.add(
                types.KeyboardButton("🏰اطلاعات اتحاد"),
                types.KeyboardButton("💰خزانه اتحاد"),
                types.KeyboardButton("⬅️خروج از اتحاد"),
                types.KeyboardButton("❌اخراج"),
                types.KeyboardButton("☠️حذف اتحاد"),
                types.KeyboardButton("🔙 بازگشت")
            )
            bot.send_message(user_id, "لطفا یک گزینه رو انتخاب کن", reply_markup=keyboard)

        if message.text == "🏰وارد شدن به اتحاد":
            if user["user_clan"] == None:
                user_working[user_id] = {"work": "vorood_clan", "step": 1, "user": user_id, "clan": None}
                bot.send_message(user_id, "لطفا نام اتحاد مورد نظر را وارد کنید")

        elif message.text == "🏰ساخت یک اتحاد":
            if user["user_clan"] == None:
                user_working[user_id] = {"work": "create_clan", "step": 1, "user": user_id}
                bot.send_message(user_id, "لطفا نام اتحاد را وارد کنید\n💎هزینه ساخت: 50 الماس")

        elif message.text == "🏰اطلاعات اتحاد":
            for clan in clans:
                if clan["name"] == user["user_clan"]:
                    bot.send_message(
                        chat_id=user_id,
                        text=(
                            f"📊اطلاعات اتحاد:\n"
                            f"🏰نام اتحاد: {clan['name']}\n"
                            f"👑لیدر اتحاد: {clan['leader_id']}\n"
                            f"-----------\n\n"
                            f"📃لیست اعضا:\n"
                            f"{clan['members']}\n"
                            f"💰آمار خزانه\n\n"
                            f"⚙️آهن خزانه: {clan['treasury']['iron']}\n"
                            f"🔋باتری خزانه: {clan['treasury']['battery']}\n"
                            f"🤖ربات خزانه: {clan['treasury']['robot']}"
                        )
                    )
                    return

        elif message.text == "💰خزانه اتحاد":
            keys = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
            keys.add(
                types.KeyboardButton("➕اهدای منابع به خزانه"),
                types.KeyboardButton("➖درخواست از خزانه"),
                types.KeyboardButton("🔙 بازگشت")
            )
            for clan in clans:
                if user["user_clan"] == clan["name"]:
                    bot.send_message(user_id, f"🏰خزانه اتحاد {clan['name']}\n\n💰منابع خزانه:\n\n⚙️آهن: {clan  ['treasury']['iron']}\n🔋باتری: {clan['treasury']['battery']}\n🤖ربات: {clan['treasury']['robot']}    \n\nچه کاری میخواهید انجام دهید؟", reply_markup=keys)
                    return

        elif message.text == "➕اهدای منابع به خزانه":
            keys = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
            keys.add(
                types.KeyboardButton("➕اهدای آهن⚙️"),
                types.KeyboardButton("➕اهدای باتری🔋"),
                types.KeyboardButton("➕اهدای ربات🤖"),
                types.KeyboardButton("🔙 بازگشت")
            )
            bot.send_message(user_id, "انتخاب کنید", reply_markup=keys)

        elif message.text == "➖درخواست از خزانه":
            keys = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
            keys.add(
                types.KeyboardButton("📤برداشت آهن⚙️"),
                types.KeyboardButton("📤برداشت باتری🔋"),
                types.KeyboardButton("📤برداشت ربات🤖"),
                types.KeyboardButton("🔙 بازگشت")
            )
            bot.send_message(user_id, "انتخاب کنید", reply_markup=keys)

        elif message.text == "➕اهدای آهن⚙️":
            user_working[user_id] = {"work": "clan_ehda_iron", "clan":user["user_clan"]}
            bot.send_message(user_id, "مقدار مورد نظر را وارد کنید")

        elif message.text == "➕اهدای باتری🔋":
            user_working[user_id] = {"work": "clan_ehda_battery", "clan":user["user_clan"]}
            bot.send_message(user_id, "مقدار مورد نظر را وارد کنید")

        elif message.text == "➕اهدای ربات🤖":
            user_working[user_id] = {"work": "clan_ehda_bot", "clan":user["user_clan"]}
            bot.send_message(user_id, "مقدار مورد نظر را وارد کنید")

        elif message.text == "📤برداشت آهن⚙️":
            user_working[user_id] = {"work": "clan_bardasht_iron", "clan": user["user_clan"]}
            bot.send_message(user_id, "مقدار مورد نظر را وارد کنید")

        elif message.text == "📤برداشت باتری🔋":
            user_working[user_id] = {"work": "clan_bardasht_battery", "clan": user["user_clan"]}
            bot.send_message(user_id, "مقدار مورد نظر را وارد کنید")

        elif message.text == "📤برداشت ربات🤖":
            user_working[user_id] = {"work": "clan_bardasht_bot", "clan": user["user_clan"]}
            bot.send_message(user_id, "مقدار مورد نظر را وارد کنید")

        elif message.text == "⬅️خروج از اتحاد":
            user_clan = next((clan for clan in clans if clan["name"] == user["user_clan"]), None)
            if user_clan:
                if user_clan["leader_id"] == user["user_id"]:
                    bot.send_message(user_id, "❌شما مالک اتحاد هستید باید از قسمت حذف اتحاد اقدام کنید")
                    return
                user_clan["members"].remove(user_id)
                user["user_clan"] = None
                bot.send_message(user_id, "✅با موفقیت از اتحاد خارج شدید", reply_markup=keyboard)
                save_db()
                save_clans()
                for u in user_clan["members"]:
                    bot.send_message(u, f"📣کاربر {user_id} از اتحاد خارج شد")
                return
            bot.send_message(user_id, "❌شما داخل اتحادی عضو نیستید")
            return

        elif message.text == "❌اخراج":
            user_clan = next((clan for clan in clans if clan["leader_id"] == user_id),None)
            if user_clan:
                user_working[user_id] = {"work": "delete_member_from_clan", "clan": user_clan["name"]}
                bot.send_message(user_id, "آیدی عددی کاربری که میخواهید اورا اخراج کنید را وارد کنید",  reply_markup=types.ReplyKeyboardMarkup(resize_keyboard=True).add(types.KeyboardButton("🔙 بازگشت")))
                return
            bot.send_message(user_id, "❌شما به این بخش دسترسی ندارید")

        elif message.text == "☠️حذف اتحاد":
            user_clan = next((clan for clan in clans if clan["leader_id"] == user["user_id"]), None)
            if user_clan:
                user_working[user_id] = {"work": "delete_clan", "clan": user_clan["name"]}
                bot.send_message(user_id, "🚨آیا تایید می کنید که اتحاد حذف شود؟ این عمل بازگشت ناپذیر است و پس از حذف  اتحاد هیچ هزینه یا منابعی به شما باز نمیگردد⚠️\n\nبرای تایید عدد 1 را ارسال کنید")
                return
            bot.send_message(user_id, "❌شما به این قسمت دسترسی ندارید")



        if message.text == "🌆شهر من":
            bot.send_message(message.chat.id, f"🆔 شناسه شما: {user['user_id']}\n⚙️ تعداد آهن های شما: {user ['user_iron']}\n🔋باتری: {user['user_battery']}\n🤖 تعداد ربات های شما: {user['user_bots']}\n💎 تعداد الماس  های شما: {user['user_diamonds']}\n🏆 تعداد کاپ های شما: {user['user_cup']}\n\n🏰نام اتحاد: {user ['user_clan']}")

        if message.text == "🎁جایزه روزانه":
            give_daily_reward(message, user, bot)
            return

    @bot.callback_query_handler()
    def callback_handler(call):

        User = None
        for u in db:
            if u["user_id"] == int(call.message.chat.id):
                User = u
                break

        if call.data.startswith("attack_"):
            attack(call, bot)

        elif call.data == "create_bot_number":

            keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
            back_btn = types.KeyboardButton("🔙 بازگشت")
            keyboard.add(back_btn)

            bot.send_message(
                call.message.chat.id,
                f"تعداد ربات مورد نظر را وارد کنید\n باقی مانده ایجاد:{int(User['user_iron']/50)}",
                reply_markup=keyboard
            )

            pending_create_bot[call.message.chat.id] = True

        elif call.data.startswith("clan_tayeed_vorood_"):
            requester = int(call.data.replace("clan_tayeed_vorood_",""))
            for clan in clans:
                if clan["leader_id"] == call.message.chat.id:
                    if requester in clan["join_requests"]:
                        clan["join_requests"].remove(requester)
                        clan["members"].append(requester)
                        for user in db:
                            if user["user_id"] == requester:
                                user["user_clan"] = clan["name"]
                                bot.send_message(user["user_id"], "✅درخواست عضویت شما با موفقیت تایید شد.")
                                save_db()
                                break
                        for u in clan["members"]:
                            bot.send_message(u, f"📣کاربر {requester} به اتحاد اضافه شد")
                        save_clans()
                        return
                    else:
                        return
        elif call.data.startswith("clan_rad_vorood_"):
            requester = int(call.data.replace("clan_rad_vorood_", ""))
            for clan in clans:
                if clan["leader_id"] == call.message.chat.id:
                    if requester in clan["join_requests"]:
                        clan["join_requests"].remove(requester)
                        save_clans()
                        bot.send_message(call.message.chat.id, "✅درخواست با موفقیت رد شد")
                        bot.send_message(requester, f"❌متاسفانه درخواست عضویت شما در اتحاد {clan['name']} رد شد.")
                        return
                    else:
                        return
        elif call.data.startswith("clan_tayeed_bardasht"):
            try:
                x = call.data.replace("clan_tayeed_bardasht", "")
                resource, target_id, amount = x.split("_")
                target_id = int(target_id)
                amount = int(amount)
                target_clan = None

                for clan in clans:
                    if clan["leader_id"] == call.message.chat.id:
                        target_clan = clan

                if not target_clan:
                    bot.answer_callback_query(call.id,"یافت نشد")
                    return

                if target_clan["treasury"][resource] < amount:
                    return
                target_clan["treasury"][resource] -= amount



                for user in db:
                    if user["user_id"] == target_id:
                        if resource == "iron":
                            user["user_iron"] += amount
                            resource_text = "آهن"
                        elif resource == "battery":
                            user["user_battery"] += amount
                            resource_text = "باتری"
                        elif resource == "robot":
                            user["user_bots"] += amount
                            resource_text = "ربات"
                # target_clan["treasury"]["requests"].pop("7282802549")
                del target_clan["treasury"]["requests"]
                save_clans()
                save_db()

                bot.edit_message_text(
                    chat_id=call.message.chat.id,
                    message_id= target_clan["treasury"]["requests"][target_id],
                    text=f"✅ درخواست {target_id} برای {amount} {resource_text} تایید شد"
                )
                bot.send_message(target_id, "✅درخواست شما از خزانه با موفقیت تایید شد")
                for u in target_clan["members"]:
                    bot.send_message(u,f"📣 درخواست {target_id} برای {amount} {resource_text} از خزانه تایید شد✅")

            except Exception as e:
                print(e)

        elif call.data.startswith("clan_rad_bardasht"):
            target_id = int(call.data.replace("clan_rad_bardasht", ""))
            user = next((u for u in db if u["user_id"] == target_id), None)
            target_clan = next((c for c in clans if c["name"] == user["user_clan"]),None)
            bot.send_message(target_id, "❌درخواست برداشت شما از خزانه رد شد")
            bot.edit_message_text(
                chat_id = call.message.chat.id,
                message_id = target_clan["treasury"]["requests"][target_id],
                text="❌درخواست رد شد"
            )
            # target_clan["treasury"]["requests"].pop(str(target_id))
            del target_clan["treasury"]["requests"]
            save_clans()
            for u in target_clan["members"]:
                bot.send_message(u, f"📣درخواست {target_id} از خزانه رد شد")



    @app.route(f"/{TOKEN}", methods = ["POST"])
    def webhoook():
        #try:
            #print("==== WEBHOOK CALLED ====")

            #try:
                #print("Loading DB...")
                #print("id db before load:",id(db))
                #load_db()
                #print("id db after load:",id(db))
                #print("DB AFTER LOAD inside webhook:", db)

            #except Exception as e:
                #print("ERROR IN load_db:", e)

            #try:
                #print("Loading clans...")
                #load_clans()
                #print("CLANS AFTER LOAD inside webhook:", clans)
 
            #except Exception as e:
                #print("ERROR IN load_clans:", e)
            raw = request.get_data().decode("utf-8")
            #print(f"📦 Raw update: {raw}")
            update = types.Update.de_json(raw)
            #print(f"✅ Parsed update: {update}")
            bot.process_new_updates([update])
            return "OK", 200
        #except Exception as e:
           # print(f"❌ FATAL ERROR in webhook: {e}")
            #import traceback
            #traceback.print_exc()
            #return "Error", 500

    @app.route(("/"))
    def index():
        return "🤖: Bot is running!", 200

    if __name__ == "__main__":
        bot.remove_webhook()
        bot.set_webhook("https://lashameub-alireza-sadeghian3143-h6fgw74k.leapcell.dev/webhook")
        app.run(host="0.0.0.0",port=8080)
except Exception as e:
    print("❌Error:",e)
    pass
