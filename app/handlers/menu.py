from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from app.config import settings
from app.keyboards import main_menu, back_menu
from app.db import audit, recent_audit

router = Router()

SECTIONS = {
    "hetzner": ("🇩🇪 مدیریت Hetzner", "نمایش فهرست سرورها، وضعیت، منابع و جزئیات حساب در مرحله اتصال API فعال می‌شود."),
    "arvan": ("🇮🇷 مدیریت Arvan", "مدیریت منابع و سرویس‌های آروان پس از تنظیم API فعال می‌شود."),
    "cloudflare": ("☁️ مدیریت Cloudflare", "نمایش Zoneها و رکوردهای DNS؛ تغییرات DNS با تأیید دوباره ادمین انجام خواهد شد."),
    "pasarguard": ("🎛 مدیریت PasarGuard", "مدیریت پنل‌ها، کاربران، Inboundها، مصرف و تاریخ انقضا پس از اتصال API فعال می‌شود."),
    "monitoring": ("🖥 مانیتورینگ سرورها", "در نسخه بعدی: وضعیت آنلاین، CPU، RAM، دیسک، ترافیک و هشدار قطعی."),
    "domains": ("🌐 دامنه و SSL", "در نسخه بعدی: تاریخ انقضای دامنه، اعتبار SSL و یادآوری تمدید."),
    "backups": ("💾 بکاپ و بازیابی", "در نسخه بعدی: زمان‌بندی بکاپ، بررسی موفقیت و گزارش بازیابی."),
    "alerts": ("🔔 هشدارها و انقضا", "در نسخه بعدی: هشدار مصرف، اتمام حجم، انقضای سرویس و قطعی سرور."),
    "settings": ("⚙️ تنظیمات", "تنظیمات اتصال و مدیریت ادمین‌ها فقط در دسترس ادمین اصلی خواهد بود."),
}

def is_admin(user_id: int) -> bool:
    return user_id in settings.admins

async def deny(message_or_callback):
    if isinstance(message_or_callback, CallbackQuery):
        await message_or_callback.answer("دسترسی مجاز نیست.", show_alert=True)
    else:
        await message_or_callback.answer("⛔ دسترسی شما به این ربات مجاز نیست.")

@router.message(CommandStart())
async def start(message: Message):
    if not is_admin(message.from_user.id):
        await deny(message)
        return
    await audit(message.from_user.id, "start", "ورود به ربات")
    await message.answer(
        "🚀 به <b>NET PLUS SERVER MANAGER</b> خوش آمدید.\n\n"
        "پنل مدیریت مرکزی سرورها و سرویس‌های شما:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

@router.callback_query(F.data == "home")
async def home(call: CallbackQuery):
    if not is_admin(call.from_user.id):
        await deny(call)
        return
    await call.message.edit_text("🚀 <b>NET PLUS SERVER MANAGER</b>\nمنوی اصلی:", reply_markup=main_menu(), parse_mode="HTML")
    await call.answer()

@router.callback_query()
async def menu_router(call: CallbackQuery):
    if not is_admin(call.from_user.id):
        await deny(call)
        return
    key = call.data
    if key == "dashboard":
        text = (
            "📊 <b>داشبورد NET PLUS</b>\n\n"
            "وضعیت ربات: 🟢 فعال\n"
            "اتصال دیتاسنترها: ⚪ در انتظار تنظیم API\n"
            "اتصال PasarGuard: ⚪ در انتظار تنظیم API\n"
            "مانیتورینگ: ⚪ در انتظار راه‌اندازی Agent"
        )
    elif key == "audit":
        rows = await recent_audit()
        lines = ["🧾 <b>آخرین عملیات ثبت‌شده</b>", ""]
        if rows:
            for uid, action, details, created in rows:
                lines.append(f"• {created} | {uid} | {action} | {details}")
        else:
            lines.append("هنوز گزارشی ثبت نشده است.")
        text = "\n".join(lines)
    elif key in SECTIONS:
        title, description = SECTIONS[key]
        text = f"<b>{title}</b>\n\n{description}"
    else:
        await call.answer("گزینه ناشناخته است.", show_alert=True)
        return
    await audit(call.from_user.id, f"open:{key}")
    await call.message.edit_text(text, reply_markup=back_menu(), parse_mode="HTML")
    await call.answer()
