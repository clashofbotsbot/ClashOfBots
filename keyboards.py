from telebot import types


keyboard_first = types.ReplyKeyboardMarkup()
keyboard_first.add(
        types.KeyboardButton("🏆برترین ها🏆"),
        types.KeyboardButton("🤺حمله"),
        types.KeyboardButton("☠️انتقام"),
        types.KeyboardButton("⛏️استخراج"),
        types.KeyboardButton("🤖ربات ها"),
        types.KeyboardButton("⚙️منابع"),
        types.KeyboardButton("🌆شهر من"),
        types.KeyboardButton("🏰اتحاد"),
        types.KeyboardButton("🎁جایزه روزانه"),
        types.KeyboardButton("💎الماس های من")
    )


keyboard_admin = types.ReplyKeyboardMarkup(row_width=2)
keyboard_admin.add(
    types.KeyboardButton("🎁منابع همگانی"),
    types.KeyboardButton("❌کسر منابع همگانی"),
    types.KeyboardButton("⚙️اهدا منابع تکی🔋"),
    types.KeyboardButton("❌⚙️کسر منابع تکی🔋"),
    types.KeyboardButton("🏆اهدای جام"),
    types.KeyboardButton("❌🏆کسر جام"),
    types.KeyboardButton("🏆⛏️ نصف کردن جام همگانی"),
    types.KeyboardButton("💎اهدای الماس"),
    types.KeyboardButton("📃لیست اتحاد ها🏰"),
    types.KeyboardButton("🏰مشخصات اتحاد"),
    types.KeyboardButton("👤مشخصات کاربر"),
    types.KeyboardButton("🗣️پیام همگانی"),
    types.KeyboardButton("خروج از پنل")
)