from database import *
from telebot import types
import time
import random
from keyboards import keyboard_first
last_attack = {}

def entegham(message, bot):
    user_id = message.chat.id
    now = time.time()
    if message.chat.id in last_attack:
        diff = now - last_attack[message.chat.id]
        if diff < 60:
            remaining = int(60 - diff)
            bot.send_message(message.chat.id, f"⛔ باید {remaining} ثانیه دیگه صبر کنی!")
            return
        
    user_working[user_id] = {"work": "entegham"}
    bot.send_message(user_id, "آیدی کاربری که میخواهید از آن انتقام بگیرید را وارد کنید", reply_markup=types.ReplyKeyboardMarkup(resize_keyboard=True).add(types.KeyboardButton("🔙 بازگشت")))
    return

def attack_handler(message, bot):
    if len(db) == 1:
        print("NO ATTAK")
        return
    now = time.time()
    if message.chat.id in last_attack:
        diff = now - last_attack[message.chat.id]
        if diff < 60:
            remaining = int(60 - diff)
            bot.send_message(message.chat.id, f"⛔ باید {remaining} ثانیه دیگه صبر کنی!")
            return
    
    while True:
        user_hadaf = random.choice(db) 
        if user_hadaf["user_id"] != message.chat.id:
            break
    clan_user_hadaf = user_hadaf["user_clan"] if user_hadaf["user_clan"] else ""
    keyboard = types.InlineKeyboardMarkup()
    btn_attak = types.InlineKeyboardButton("حمله", callback_data=f"attack_{user_hadaf['user_id']}")
    keyboard.add(btn_attak)
    bot.send_message(message.chat.id, f"کاربر هدف: {user_hadaf['user_id']}\n🤖تعداد ربات: مخفی\n⚙️تعداد اهن: {user_hadaf['user_iron']}\n🔋تعداد باتری: {user_hadaf['user_battery']}\n🏰اتحاد: {clan_user_hadaf}" ,reply_markup=keyboard)

def attack(call, bot):
    attack_id = call.data.replace("attack_", "")
    attacked_user = None
    attacker_user = None
    for user in db:
        if str(user["user_id"]) == attack_id:
            attacked_user = user
        if user["user_id"] == call.message.chat.id:
            attacker_user = user
    now = time.time()
    if call.message.chat.id in last_attack:
        diff = now - last_attack[call.message.chat.id]
        if diff < 60:
            remaining = int(60 - diff)
            bot.send_message(call.message.chat.id, f"⛔ باید {remaining} ثانیه دیگه صبر کنی!")
            return
    if attacker_user["user_battery"] > attacked_user["user_bots"] / 100:
        if attacked_user["user_bots"] < attacker_user["user_bots"]:
            if attacker_user["user_cup"] > 2500:
                ji = 25000
                jb = 25
            elif attacker_user["user_cup"] > 1500:
                ji = 15000
                jb = 15
            elif attacker_user["user_cup"] > 1000:
                ji = 10000
                jb = 10
            elif attacker_user["user_cup"] > 500:
                ji = 5000
                jb = 5
            else:
                ji = 2000
                jb = 2
            loot_iron = round(attacked_user["user_iron"] / 3)
            loot_battery = round(attacked_user["user_battery"] /10)
            lost_battery = round(attacked_user["user_bots"] / 100)
            attacked_user["user_iron"] -= loot_iron
            attacker_user["user_iron"] += (loot_iron + ji)
            attacked_user["user_battery"] -= loot_battery
            attacker_user["user_battery"] += (loot_battery + jb)
            talafat = attacked_user["user_bots"]
            attacker_user["user_bots"] -= talafat
            attacked_user["user_bots"] -= talafat
            attacker_user["user_cup"] += 10
            if attacked_user["user_cup"] > 0:
                attacked_user["user_cup"] -= 5
            attacker_user["user_battery"] -= lost_battery
            
            last_attack[attacker_user["user_id"]] = now
            save_db()
            try:
                bot.send_message(call.message.chat.id, f"🤖 حمله به {attacked_user['user_id']} با موفقیت انجام شد✅\n❌تلفات ربات: {talafat}\n❌🔋باتری از دست رفته: {lost_battery}\n\n📌منابع جمع آوریشده:\n⚙️آهن: {loot_iron}\n🔋باتری: {loot_battery}\n🎁جایزه کاپ:{ji} آهن و {jb} باتری\n🏆کاپ:+10\n\n🤖: به امید پیروزی های بعدی!", reply_markup=keyboard_first)
                bot.send_message(attack_id,f"❌❌❌ کاربر {attacker_user['user_id']} به شما حمله کرد\nتلفات:{talafat} ربات\nمنابع از دست رفته:\n⚙️ آهن: {loot_iron}\n🔋باتری: {loot_battery}\n🏆کاپ: -5")
            except:
                return
        elif attacked_user["user_bots"] > attacker_user["user_bots"]:
            talafat = attacker_user["user_bots"]
            attacker_user["user_bots"] -= talafat
            attacked_user["user_bots"] -= talafat
            if attacker_user["user_cup"] > 0:
                attacker_user["user_cup"] -= 5
            attacked_user["user_cup"] += 10
            lost_battery = round(attacker_user["user_bots"] / 100)
            attacker_user["user_battery"] -= lost_battery
            save_db()
            try:
                bot.send_message(call.message.chat.id, f"❌❌اوه متاسفانه کاربر {attacked_user['user_id']} رباتهای زیادی داشت... ما باختیم\n\n☠️تلفات ربات: {talafat}\n🔋باتری از دست رفته: {lost_battery}\n🏆کاپ: -5", reply_markup=keyboard_first)
                bot.send_message(attack_id, f"❌❌کاربر {attacker_user['user_id']} به ما حمله کرد اما خوشبختانهربات های ما بیشتر بود!✅\n\n☠️تلفات ربات: {talafat}\n🏆کاپ: +10")
            except:
                return
    else:
        bot.send_message(call.message.chat.id, "❌شما باتری کافی برای حمله ندارید")
        
    save_db()
