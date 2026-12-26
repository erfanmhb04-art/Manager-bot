from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    rows = [
        [InlineKeyboardButton(text="📊 داشبورد", callback_data="dashboard")],
        [InlineKeyboardButton(text="🇩🇪 مدیریت Hetzner", callback_data="hetzner"),
         InlineKeyboardButton(text="🇮🇷 مدیریت Arvan", callback_data="arvan")],
        [InlineKeyboardButton(text="☁️ Cloudflare", callback_data="cloudflare"),
         InlineKeyboardButton(text="🎛 پنل PasarGuard", callback_data="pasarguard")],
        [InlineKeyboardButton(text="🖥 سرورها و مانیتورینگ", callback_data="monitoring")],
        [InlineKeyboardButton(text="🌐 دامنه و SSL", callback_data="domains"),
         InlineKeyboardButton(text="💾 بکاپ", callback_data="backups")],
        [InlineKeyboardButton(text="🔔 هشدارها و انقضا", callback_data="alerts")],
        [InlineKeyboardButton(text="🧾 گزارش عملیات", callback_data="audit"),
         InlineKeyboardButton(text="⚙️ تنظیمات", callback_data="settings")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)

def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ بازگشت به منوی اصلی", callback_data="home")]
    ])
