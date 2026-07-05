"""
settings.py — Bot sozlamalari (admin)
Hamma sozlamalar DB da saqlanadi, Render kerak emas.
"""

import logging
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
from aiogram.exceptions import TelegramBadRequest

from database import SettingsDB, AdminDB
from keyboards.main_kb import get_cancel_keyboard, get_admin_main_keyboard
from config import config

logger = logging.getLogger(__name__)
router = Router(name="admin_settings")


# ==============================
# YORDAMCHI FUNKSIYA
# ==============================

async def get_setting(key: str, default: str) -> str:
    val = await SettingsDB.get(key, "")
    return val if val else default


# ==============================
# ASOSIY SOZLAMALAR MENYUSI
# ==============================

@router.callback_query(F.data == "admin:settings")
async def settings_menu(callback: CallbackQuery, t, lang: str, is_admin: bool, admin_level: str):
    if admin_level not in ("president", "head"):
        await callback.answer(t.ERROR_PERMISSION_DENIED, show_alert=True)
        return

    from keyboards.inline_kb import InlineKeyboardBuilder, InlineKeyboardButton
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text=("💎 Premium prices" if lang == "en" else ("💎 Цены Premium" if lang == "ru" else "💎 Premium narxlari")),
        callback_data="settings:premium"
    ))
    builder.row(InlineKeyboardButton(
        text=("💳 Card number" if lang == "en" else ("💳 Номер карты" if lang == "ru" else "💳 Karta raqami")),
        callback_data="settings:card"
    ))
    builder.row(InlineKeyboardButton(
        text=("📢 Channel settings" if lang == "en" else ("📢 Настройки канала" if lang == "ru" else "📢 Kanal sozlamalari")),
        callback_data="settings:channels"
    ))
    builder.row(InlineKeyboardButton(
        text=("🎁 Referral settings" if lang == "en" else ("🎁 Настройки реферала" if lang == "ru" else "🎁 Referal sozlamalari")),
        callback_data="settings:referral"
    ))
    builder.row(InlineKeyboardButton(
        text=("🛡 Anti-flood" if lang == "en" else ("🛡 Анти-флуд" if lang == "ru" else "🛡 Anti-flood")),
        callback_data="settings:antiflood"
    ))
    builder.row(InlineKeyboardButton(
        text=("🔧 Maintenance mode" if lang == "en" else ("🔧 Тех. работы" if lang == "ru" else "🔧 Texnik ishlar")),
        callback_data="settings:maintenance"
    ))
    builder.row(InlineKeyboardButton(text="🔙", callback_data="admin:panel"))

    try:
        await callback.message.edit_text(
            ("⚙️ <b>Bot Settings</b>" if lang == "en" else ("⚙️ <b>Настройки бота</b>" if lang == "ru" else "⚙️ <b>Bot sozlamalari</b>")),
            reply_markup=builder.as_markup(),
            parse_mode="HTML"
        )
    except Exception:
        await callback.message.answer(
            ("⚙️ <b>Bot Settings</b>" if lang == "en" else ("⚙️ <b>Настройки бота</b>" if lang == "ru" else "⚙️ <b>Bot sozlamalari</b>")),
            reply_markup=builder.as_markup(),
            parse_mode="HTML"
        )
    await callback.answer()


# ==============================
# PREMIUM NARXLARI
# ==============================

@router.callback_query(F.data == "settings:premium")
async def premium_settings(callback: CallbackQuery, lang: str):
    p1 = await get_setting("premium_price_1m", str(config.premium.price_1_month))
    p3 = await get_setting("premium_price_3m", str(config.premium.price_3_month))
    p12 = await get_setting("premium_price_1y", str(config.premium.price_1_year))
    s1 = await get_setting("premium_stars_1m", str(config.premium.stars_1_month))
    s3 = await get_setting("premium_stars_3m", str(config.premium.stars_3_month))
    s12 = await get_setting("premium_stars_1y", str(config.premium.stars_1_year))
    early = await get_setting("premium_early_hours", str(config.premium.early_access_hours))
    trial = await get_setting("premium_trial_days", str(config.premium.trial_days))

    text = (
        f"💎 <b>Premium Settings</b>\n\n"
        f"💰 1 month: <b>{p1} UZS</b> | ⭐ {s1} Stars\n"
        f"💰 3 months: <b>{p3} UZS</b> | ⭐ {s3} Stars\n"
        f"💰 1 year: <b>{p12} UZS</b> | ⭐ {s12} Stars\n\n"
        f"⏰ Early access: <b>{early} hours</b>\n"
        f"🎁 Trial: <b>{trial} days</b>"
    ) if lang == "en" else (
        f"💎 <b>Настройки Premium</b>\n\n"
        f"💰 1 месяц: <b>{p1} сум</b> | ⭐ {s1} Stars\n"
        f"💰 3 месяца: <b>{p3} сум</b> | ⭐ {s3} Stars\n"
        f"💰 1 год: <b>{p12} сум</b> | ⭐ {s12} Stars\n\n"
        f"⏰ Ранний доступ: <b>{early} ч</b>\n"
        f"🎁 Пробный: <b>{trial} дн</b>"
    ) if lang == "ru" else (
        f"💎 <b>Premium sozlamalari</b>\n\n"
        f"💰 1 oy: <b>{p1} so'm</b> | ⭐ {s1} Stars\n"
        f"💰 3 oy: <b>{p3} so'm</b> | ⭐ {s3} Stars\n"
        f"💰 1 yil: <b>{p12} so'm</b> | ⭐ {s12} Stars\n\n"
        f"⏰ Erta kirish: <b>{early} soat</b>\n"
        f"🎁 Trial: <b>{trial} kun</b>"
    )

    from keyboards.inline_kb import InlineKeyboardBuilder, InlineKeyboardButton
    builder = InlineKeyboardBuilder()
    items = [
        (("💰 1 month price" if lang == "en" else ("💰 Цена 1 мес" if lang == "ru" else "💰 1 oy narxi")), "settings:premium:price_1m"),
        (("💰 3 month price" if lang == "en" else ("💰 Цена 3 мес" if lang == "ru" else "💰 3 oy narxi")), "settings:premium:price_3m"),
        (("💰 1 year price" if lang == "en" else ("💰 Цена 1 год" if lang == "ru" else "💰 1 yil narxi")), "settings:premium:price_1y"),
        ("⭐ 1 oy Stars" , "settings:premium:stars_1m"),
        ("⭐ 3 oy Stars" , "settings:premium:stars_3m"),
        ("⭐ 1 yil Stars", "settings:premium:stars_1y"),
        (("⏰ Early access hours" if lang == "en" else ("⏰ Ранний доступ" if lang == "ru" else "⏰ Erta kirish soati")), "settings:premium:early_hours"),
        (("🎁 Trial days" if lang == "en" else ("🎁 Пробный период" if lang == "ru" else "🎁 Trial kunlar")), "settings:premium:trial_days"),
    ]
    for label, cb in items:
        builder.row(InlineKeyboardButton(text=label, callback_data=cb))
    builder.row(InlineKeyboardButton(text="🔙", callback_data="admin:settings"))

    try:
        await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    except TelegramBadRequest:
        pass
    await callback.answer()


@router.callback_query(F.data.startswith("settings:premium:"))
async def premium_setting_edit(callback: CallbackQuery, state: FSMContext, lang: str):
    field = callback.data.split(":")[2]

    labels = {
        "price_1m": ("1 oy narxi (so'm)", "Цена за 1 месяц (сум)", "1 month price (UZS)"),
        "price_3m": ("3 oy narxi (so'm)", "Цена за 3 месяца (сум)", "3 month price (UZS)"),
        "price_1y": ("1 yil narxi (so'm)", "Цена за 1 год (сум)", "1 year price (UZS)"),
        "stars_1m": ("1 oy uchun Stars soni", "Stars за 1 месяц", "Stars for 1 month"),
        "stars_3m": ("3 oy uchun Stars soni", "Stars за 3 месяца", "Stars for 3 months"),
        "stars_1y": ("1 yil uchun Stars soni", "Stars за 1 год", "Stars for 1 year"),
        "early_hours": ("Erta kirish soati (masalan: 24)", "Часов раннего доступа (напр: 24)", "Early access hours (e.g. 24)"),
        "trial_days": ("Trial kunlar soni (masalan: 3)", "Дней пробного периода (напр: 3)", "Trial days count (e.g. 3)"),
    }

    label = labels.get(field, ("Yangi qiymat", "Новое значение", "New value"))
    if lang == "en":
        text = f"✏️ Enter {label[2]}:"
    elif lang == "ru":
        text = f"✏️ Введите {label[1]}:"
    else:
        text = f"✏️ {label[0]} yozing:"

    await state.set_state(f"settings:premium:{field}")
    await state.update_data(field=f"premium_{field}")
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(text, reply_markup=get_cancel_keyboard())
    await callback.answer()


@router.message(StateFilter(
    "settings:premium:price_1m", "settings:premium:price_3m", "settings:premium:price_1y",
    "settings:premium:stars_1m", "settings:premium:stars_3m", "settings:premium:stars_1y",
    "settings:premium:early_hours", "settings:premium:trial_days"
), F.text.in_(["❌ Bekor qilish", "❌ Отмена", "❌ Cancel"]))
async def premium_setting_cancel(message: Message, t, lang: str, state: FSMContext, admin_level: str = "user"):
    await state.clear()
    await message.answer(t.MAIN_MENU, reply_markup=get_admin_main_keyboard(lang, admin_level))


@router.message(StateFilter(
    "settings:premium:price_1m", "settings:premium:price_3m", "settings:premium:price_1y",
    "settings:premium:stars_1m", "settings:premium:stars_3m", "settings:premium:stars_1y",
    "settings:premium:early_hours", "settings:premium:trial_days"
))
async def premium_setting_save(message: Message, db_user, t, lang: str, state: FSMContext, admin_level: str):
    value = message.text.strip()
    if not value.isdigit():
        await message.answer(("❌ Please enter a number only!" if lang == "en" else ("❌ Введите только число!" if lang == "ru" else "❌ Faqat raqam kiriting!")))
        return

    data = await state.get_data()
    key = data.get("field", "")
    await SettingsDB.set(key, value, db_user.id)
    await state.clear()

    await AdminDB.log_action(admin_id=db_user.id, admin_level=admin_level, action=f"update_{key}", details=value)
    await message.answer(
        (f"✅ Updated: <b>{value}</b>" if lang == "en"
         else (f"✅ Обновлено: <b>{value}</b>" if lang == "ru"
               else f"✅ Yangilandi: <b>{value}</b>")),
        reply_markup=get_admin_main_keyboard(lang, admin_level),
        parse_mode="HTML"
    )


# ==============================
# KARTA RAQAMI
# ==============================

@router.callback_query(F.data == "settings:card")
async def card_settings(callback: CallbackQuery, lang: str, t, admin_level: str):
    if admin_level not in ("president", "head"):
        await callback.answer(t.ERROR_PERMISSION_DENIED, show_alert=True)
        return

    card = await get_setting("payment_card_number", "Sozlanmagan")
    card_name = await get_setting("payment_card_name", "")

    text = (
        f"💳 <b>Payment Card Settings</b>\n\n"
        f"Card number: <code>{card}</code>\n"
        f"Cardholder: <b>{card_name or '—'}</b>\n\n"
        f"<i>This card is shown to users when paying for Premium</i>"
    ) if lang == "en" else (
        f"💳 <b>Настройки карты оплаты</b>\n\n"
        f"Номер карты: <code>{card}</code>\n"
        f"Владелец: <b>{card_name or '—'}</b>\n\n"
        f"<i>Эта карта показывается пользователям при оплате Premium</i>"
    ) if lang == "ru" else (
        f"💳 <b>To'lov karta sozlamalari</b>\n\n"
        f"Karta raqami: <code>{card}</code>\n"
        f"Karta egasi: <b>{card_name or '—'}</b>\n\n"
        f"<i>Foydalanuvchilar premium uchun to'lov qilganda shu karta ko'rsatiladi</i>"
    )

    from keyboards.inline_kb import InlineKeyboardBuilder, InlineKeyboardButton
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text=("✏️ Change card number" if lang == "en" else ("✏️ Изменить номер карты" if lang == "ru" else "✏️ Karta raqamini o'zgartirish")),
        callback_data="settings:card:number"
    ))
    builder.row(InlineKeyboardButton(
        text=("✏️ Change cardholder name" if lang == "en" else ("✏️ Изменить имя владельца" if lang == "ru" else "✏️ Karta egasini o'zgartirish")),
        callback_data="settings:card:name"
    ))
    builder.row(InlineKeyboardButton(text="🔙", callback_data="admin:settings"))

    try:
        await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    except TelegramBadRequest:
        pass
    await callback.answer()


@router.callback_query(F.data.in_(["settings:card:number", "settings:card:name"]))
async def card_edit_start(callback: CallbackQuery, state: FSMContext, lang: str, t, admin_level: str):
    if admin_level not in ("president", "head"):
        await callback.answer(t.ERROR_PERMISSION_DENIED, show_alert=True)
        return

    field = callback.data.split(":")[2]
    if field == "number":
        text = ("💳 Enter the new card number:\nExample: <code>8600 1234 5678 9012</code>" if lang == "en" else ("💳 Введите новый номер карты:\nНапр: <code>8600 1234 5678 9012</code>" if lang == "ru" else "💳 Yangi karta raqamini yozing:\nMasalan: <code>8600 1234 5678 9012</code>"))
        await state.set_state("settings:card:number")
    else:
        text = ("👤 Enter the cardholder name:" if lang == "en" else ("👤 Введите имя владельца карты:" if lang == "ru" else "👤 Karta egasining ismini yozing:"))
        await state.set_state("settings:card:name")

    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(text, reply_markup=get_cancel_keyboard(), parse_mode="HTML")
    await callback.answer()


@router.message(StateFilter("settings:card:number", "settings:card:name"),
                F.text.in_(["❌ Bekor qilish", "❌ Отмена", "❌ Cancel"]))
async def card_edit_cancel(message: Message, t, lang: str, state: FSMContext, admin_level: str = "user"):
    await state.clear()
    await message.answer(t.MAIN_MENU, reply_markup=get_admin_main_keyboard(lang, admin_level))


@router.message(StateFilter("settings:card:number", "settings:card:name"))
async def card_edit_save(message: Message, db_user, t, lang: str, state: FSMContext, admin_level: str):
    if admin_level not in ("president", "head"):
        await message.answer(t.ERROR_PERMISSION_DENIED, reply_markup=get_admin_main_keyboard(lang, admin_level))
        await state.clear()
        return

    current_state = await state.get_state()
    value = message.text.strip()

    if "number" in current_state:
        key = "payment_card_number"
    else:
        key = "payment_card_name"

    await SettingsDB.set(key, value, db_user.id)
    await state.clear()
    await AdminDB.log_action(admin_id=db_user.id, admin_level=admin_level, action=f"update_{key}", details=value)
    if lang == "ru":
        msg_text = "✅ Обновлено!"
    elif lang == "en":
        msg_text = "✅ Updated!"
    else:
        msg_text = "✅ Yangilandi!"
    await message.answer(msg_text, reply_markup=get_admin_main_keyboard(lang, admin_level))


# ==============================
# KANAL SOZLAMALARI
# ==============================

@router.callback_query(F.data.in_(["settings:channels", "admin:channels"]))
async def channels_settings(callback: CallbackQuery, lang: str, t, admin_level: str):
    if admin_level not in ("president", "head"):
        await callback.answer(t.ERROR_PERMISSION_DENIED, show_alert=True)
        return

    post_channel_id = await get_setting("post_channel_id", "")
    req_channels = await get_setting("required_channels", "")

    # Post kanalini nomi bilan ko'rsatish
    if post_channel_id:
        try:
            chat = await callback.bot.get_chat(post_channel_id)
            post_channel_text = f"<b>{chat.title}</b> (<code>{post_channel_id}</code>)"
        except Exception:
            post_channel_text = f"<code>{post_channel_id}</code> ⚠️ (topilmadi)"
    else:
        post_channel_text = ("Not set" if lang == "en" else ("Не настроен" if lang == "ru" else "Sozlanmagan"))

    # Majburiy kanallarni nomlari bilan ko'rsatish
    if req_channels:
        channel_list = [c.strip() for c in req_channels.split(",") if c.strip()]
        channel_lines = []
        for ch in channel_list:
            try:
                chat = await callback.bot.get_chat(ch)
                channel_lines.append(f"• <b>{chat.title}</b> ({ch})")
            except Exception:
                channel_lines.append(f"• {ch} ⚠️")
        req_channels_text = "\n".join(channel_lines) if channel_lines else (("None" if lang == "en" else ("Нет" if lang == "ru" else "Hech qaysi")))
    else:
        req_channels_text = ("None" if lang == "en" else ("Нет" if lang == "ru" else "Hech qaysi"))

    text = (
        f"📢 <b>Channel Settings</b>\n\n"
        f"📌 Post channel:\n{post_channel_text}\n\n"
        f"🔒 Required subscription channels:\n{req_channels_text}"
    ) if lang == "en" else (
        f"📢 <b>Настройки каналов</b>\n\n"
        f"📌 Канал постов:\n{post_channel_text}\n\n"
        f"🔒 Каналы обязательной подписки:\n{req_channels_text}"
    ) if lang == "ru" else (
        f"📢 <b>Kanal sozlamalari</b>\n\n"
        f"📌 Post kanali:\n{post_channel_text}\n\n"
        f"🔒 Majburiy obuna kanallari:\n{req_channels_text}"
    )

    from keyboards.inline_kb import InlineKeyboardBuilder, InlineKeyboardButton
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text=("📌 Change post channel" if lang == "en" else ("📌 Изменить канал постов" if lang == "ru" else "📌 Post kanalini o'zgartirish")),
        callback_data="settings:post_channel:edit"
    ))
    builder.row(InlineKeyboardButton(
        text=("✏️ Change subscription channels" if lang == "en" else ("✏️ Изменить каналы подписки" if lang == "ru" else "✏️ Obuna kanallarini o'zgartirish")),
        callback_data="settings:channels:edit"
    ))
    builder.row(InlineKeyboardButton(
        text=("🗑 Clear subscription channels" if lang == "en" else ("🗑 Очистить каналы подписки" if lang == "ru" else "🗑 Obuna kanallarini tozalash")),
        callback_data="settings:channels:clear"
    ))
    builder.row(InlineKeyboardButton(text="🔙", callback_data="admin:settings"))

    try:
        await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    except Exception:
        await callback.message.answer(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data == "settings:post_channel:edit")
async def post_channel_edit_start(callback: CallbackQuery, state: FSMContext, lang: str, t, admin_level: str):
    if admin_level not in ("president", "head"):
        await callback.answer(t.ERROR_PERMISSION_DENIED, show_alert=True)
        return

    await state.set_state("settings:waiting_post_channel")
    try:
        await callback.message.delete()
    except Exception:
        pass
    text = (
        "📌 Enter the channel ID:\nExample: <code>-1001234567890</code>\n\n"
        "To find the ID, forward a message to @userinfobot."
    ) if lang == "en" else (
        "📌 Введите ID канала:\nНапр: <code>-1001234567890</code>\n\n"
        "Чтобы узнать ID, перешлите сообщение в @userinfobot."
    ) if lang == "ru" else (
        "📌 Post kanalining ID sini yozing:\nMasalan: <code>-1001234567890</code>\n\n"
        "Kanal ID ni bilish uchun @userinfobot ga forward qiling."
    )
    await callback.message.answer(text, reply_markup=get_cancel_keyboard(), parse_mode="HTML")
    await callback.answer()


@router.message(StateFilter("settings:waiting_post_channel"), F.text.in_(["❌ Bekor qilish", "❌ Отмена", "❌ Cancel"]))
async def post_channel_cancel(message: Message, t, lang: str, state: FSMContext, admin_level: str = "user"):
    await state.clear()
    await message.answer(t.MAIN_MENU, reply_markup=get_admin_main_keyboard(lang, admin_level))


@router.message(StateFilter("settings:waiting_post_channel"))
async def post_channel_save(message: Message, db_user, t, lang: str, state: FSMContext, admin_level: str):
    if admin_level not in ("president", "head"):
        await message.answer(t.ERROR_PERMISSION_DENIED, reply_markup=get_admin_main_keyboard(lang, admin_level))
        await state.clear()
        return

    channel_id = message.text.strip()
    if not (channel_id.startswith("@") or (channel_id.startswith("-100") and channel_id[4:].isdigit())):
        await message.answer(
            "❌ Noto'g'ri format! Masalan: <code>-1001234567890</code>" if lang == "uz"
            else "❌ Неверный формат! Напр: <code>-1001234567890</code>",
            parse_mode="HTML"
        )
        return
    await SettingsDB.set("post_channel_id", channel_id, db_user.id)
    await state.clear()
    await AdminDB.log_action(admin_id=db_user.id, admin_level=admin_level, action="update_post_channel", details=channel_id)
    await message.answer(
        f"✅ Post kanali yangilandi: <code>{channel_id}</code>" if lang == "uz"
        else f"✅ Канал постов обновлён: <code>{channel_id}</code>",
        reply_markup=get_admin_main_keyboard(lang, admin_level), parse_mode="HTML"
    )


@router.callback_query(F.data == "settings:channels:edit")
async def channels_edit_start(callback: CallbackQuery, state: FSMContext, lang: str, t, admin_level: str):
    if admin_level not in ("president", "head"):
        await callback.answer(t.ERROR_PERMISSION_DENIED, show_alert=True)
        return

    await state.set_state("settings:waiting_channels")
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(
        "📢 Kanallarni yozing (vergul bilan):\nMasalan: @kanal1,@kanal2" if lang == "uz"
        else "📢 Введите каналы (через запятую):\nНапр: @channel1,@channel2",
        reply_markup=get_cancel_keyboard()
    )
    await callback.answer()


@router.message(StateFilter("settings:waiting_channels"), F.text.in_(["❌ Bekor qilish", "❌ Отмена", "❌ Cancel"]))
async def channels_edit_cancel(message: Message, t, lang: str, state: FSMContext, admin_level: str = "user"):
    await state.clear()
    await message.answer(t.MAIN_MENU, reply_markup=get_admin_main_keyboard(lang, admin_level))


@router.message(StateFilter("settings:waiting_channels"))
async def channels_edit_save(message: Message, db_user, t, lang: str, state: FSMContext, admin_level: str):
    if admin_level not in ("president", "head"):
        await message.answer(t.ERROR_PERMISSION_DENIED, reply_markup=get_admin_main_keyboard(lang, admin_level))
        await state.clear()
        return

    channels = message.text.strip()
    await SettingsDB.set("required_channels", channels, db_user.id)
    await state.clear()
    await AdminDB.log_action(admin_id=db_user.id, admin_level=admin_level, action="update_channels", details=channels)
    await message.answer(("✅ Channels updated!" if lang == "en" else ("✅ Каналы обновлены!" if lang == "ru" else "✅ Kanallar yangilandi!")), reply_markup=get_admin_main_keyboard(lang, admin_level))


@router.callback_query(F.data == "settings:channels:clear")
async def channels_clear(callback: CallbackQuery, db_user, lang: str, t, admin_level: str):
    if admin_level not in ("president", "head"):
        await callback.answer(t.ERROR_PERMISSION_DENIED, show_alert=True)
        return
    await SettingsDB.set("required_channels", "", db_user.id)
    await callback.answer(("✅ Channels cleared!" if lang == "en" else ("✅ Каналы очищены!" if lang == "ru" else "✅ Kanallar tozalandi!")), show_alert=True)


# ==============================
# REFERAL SOZLAMALARI
# ==============================

@router.callback_query(F.data == "settings:referral")
async def referral_settings(callback: CallbackQuery, lang: str):
    bonus = await get_setting("referral_bonus_days", str(config.referral.bonus_days))
    max_ref = await get_setting("referral_max", str(config.referral.max_referrals))

    text = (
        f"🎁 <b>Referral Settings</b>\n\n"
        f"Bonus days: <b>{bonus}</b>\n"
        f"Max referrals: <b>{max_ref}</b>"
    ) if lang == "en" else (
        f"🎁 <b>Настройки реферала</b>\n\n"
        f"Бонусных дней: <b>{bonus}</b>\n"
        f"Макс. рефералов: <b>{max_ref}</b>"
    ) if lang == "ru" else (
        f"🎁 <b>Referal sozlamalari</b>\n\n"
        f"Bonus kunlar: <b>{bonus} kun</b>\n"
        f"Maksimal referal: <b>{max_ref} ta</b>"
    )

    from keyboards.inline_kb import InlineKeyboardBuilder, InlineKeyboardButton
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text=("🎁 Change bonus days" if lang == "en" else ("🎁 Изменить бонусные дни" if lang == "ru" else "🎁 Bonus kunlarni o'zgartirish")),
        callback_data="settings:referral:bonus"
    ))
    builder.row(InlineKeyboardButton(
        text=("🔢 Change max referrals" if lang == "en" else ("🔢 Изменить макс. рефералов" if lang == "ru" else "🔢 Maks. referal sonini o'zgartirish")),
        callback_data="settings:referral:max"
    ))
    builder.row(InlineKeyboardButton(text="🔙", callback_data="admin:settings"))
    try:
        await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    except TelegramBadRequest:
        pass
    await callback.answer()


@router.callback_query(F.data.in_(["settings:referral:bonus", "settings:referral:max"]))
async def referral_edit_start(callback: CallbackQuery, state: FSMContext, lang: str):
    field = callback.data.split(":")[2]
    if field == "bonus":
        text = ("🎁 Enter the number of bonus days (e.g. 3):" if lang == "en" else ("🎁 Введите кол-во бонусных дней (напр: 3):" if lang == "ru" else "🎁 Bonus kunlar sonini yozing (masalan: 3):"))
        await state.set_state("settings:referral:bonus")
        await state.update_data(field="referral_bonus_days")
    else:
        text = ("🔢 Enter the max number of referrals (e.g. 100):" if lang == "en" else ("🔢 Введите макс. кол-во рефералов (напр: 100):" if lang == "ru" else "🔢 Maksimal referal sonini yozing (masalan: 100):"))
        await state.set_state("settings:referral:max")
        await state.update_data(field="referral_max")
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(text, reply_markup=get_cancel_keyboard())
    await callback.answer()


@router.message(StateFilter("settings:referral:bonus", "settings:referral:max"),
                F.text.in_(["❌ Bekor qilish", "❌ Отмена", "❌ Cancel"]))
async def referral_edit_cancel(message: Message, t, lang: str, state: FSMContext, admin_level: str = "user"):
    await state.clear()
    await message.answer(t.MAIN_MENU, reply_markup=get_admin_main_keyboard(lang, admin_level))


@router.message(StateFilter("settings:referral:bonus", "settings:referral:max"))
async def referral_edit_save(message: Message, db_user, t, lang: str, state: FSMContext, admin_level: str):
    value = message.text.strip()
    if not value.isdigit():
        await message.answer(("❌ Please enter a number only!" if lang == "en" else ("❌ Введите только число!" if lang == "ru" else "❌ Faqat raqam kiriting!")))
        return
    data = await state.get_data()
    key = data.get("field", "")
    await SettingsDB.set(key, value, db_user.id)
    await state.clear()
    await AdminDB.log_action(admin_id=db_user.id, admin_level=admin_level, action=f"update_{key}", details=value)
    await message.answer(("✅ Updated!" if lang == "en" else ("✅ Обновлено!" if lang == "ru" else "✅ Yangilandi!")), reply_markup=get_admin_main_keyboard(lang, admin_level))


# ==============================
# ANTI-FLOOD SOZLAMALARI
# ==============================

@router.callback_query(F.data == "settings:antiflood")
async def antiflood_settings(callback: CallbackQuery, lang: str):
    rate = await get_setting("antiflood_rate_limit", str(config.antiflood.rate_limit))
    ban = await get_setting("antiflood_ban_time", str(config.antiflood.ban_time))

    text = (
        f"🛡 <b>Anti-flood Settings</b>\n\n"
        f"Request limit: <b>{rate}/minute</b>\n"
        f"Ban duration: <b>{ban} seconds</b>"
    ) if lang == "en" else (
        f"🛡 <b>Настройки Anti-flood</b>\n\n"
        f"Лимит запросов: <b>{rate}/мин</b>\n"
        f"Время бана: <b>{ban} сек</b>"
    ) if lang == "ru" else (
        f"🛡 <b>Anti-flood sozlamalari</b>\n\n"
        f"So'rovlar chegarasi: <b>{rate}/daqiqa</b>\n"
        f"Ban muddati: <b>{ban} soniya</b>"
    )

    from keyboards.inline_kb import InlineKeyboardBuilder, InlineKeyboardButton
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text=("🔢 Change request limit" if lang == "en" else ("🔢 Изменить лимит запросов" if lang == "ru" else "🔢 So'rovlar chegarasini o'zgartirish")),
        callback_data="settings:antiflood:rate"
    ))
    builder.row(InlineKeyboardButton(
        text=("⏱ Change ban duration" if lang == "en" else ("⏱ Изменить время бана" if lang == "ru" else "⏱ Ban muddatini o'zgartirish")),
        callback_data="settings:antiflood:ban"
    ))
    builder.row(InlineKeyboardButton(text="🔙", callback_data="admin:settings"))
    try:
        await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    except TelegramBadRequest:
        pass
    await callback.answer()


@router.callback_query(F.data.in_(["settings:antiflood:rate", "settings:antiflood:ban"]))
async def antiflood_edit_start(callback: CallbackQuery, state: FSMContext, lang: str):
    field = callback.data.split(":")[2]
    if field == "rate":
        text = ("🔢 Enter the requests-per-minute limit (e.g. 30):" if lang == "en" else ("🔢 Введите лимит запросов в минуту (напр: 30):" if lang == "ru" else "🔢 Daqiqadagi so'rovlar chegarasini yozing (masalan: 30):"))
        await state.set_state("settings:antiflood:rate")
        await state.update_data(field="antiflood_rate_limit")
    else:
        text = ("⏱ Enter ban duration in seconds (e.g. 60):" if lang == "en" else ("⏱ Введите время бана в секундах (напр: 60):" if lang == "ru" else "⏱ Ban muddatini soniyada yozing (masalan: 60):"))
        await state.set_state("settings:antiflood:ban")
        await state.update_data(field="antiflood_ban_time")
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(text, reply_markup=get_cancel_keyboard())
    await callback.answer()


@router.message(StateFilter("settings:antiflood:rate", "settings:antiflood:ban"),
                F.text.in_(["❌ Bekor qilish", "❌ Отмена", "❌ Cancel"]))
async def antiflood_edit_cancel(message: Message, t, lang: str, state: FSMContext, admin_level: str = "user"):
    await state.clear()
    await message.answer(t.MAIN_MENU, reply_markup=get_admin_main_keyboard(lang, admin_level))


@router.message(StateFilter("settings:antiflood:rate", "settings:antiflood:ban"))
async def antiflood_edit_save(message: Message, db_user, t, lang: str, state: FSMContext, admin_level: str):
    value = message.text.strip()
    if not value.isdigit():
        await message.answer(("❌ Please enter a number only!" if lang == "en" else ("❌ Введите только число!" if lang == "ru" else "❌ Faqat raqam kiriting!")))
        return
    data = await state.get_data()
    key = data.get("field", "")
    await SettingsDB.set(key, value, db_user.id)
    await state.clear()
    await AdminDB.log_action(admin_id=db_user.id, admin_level=admin_level, action=f"update_{key}", details=value)
    await message.answer(("✅ Updated!" if lang == "en" else ("✅ Обновлено!" if lang == "ru" else "✅ Yangilandi!")), reply_markup=get_admin_main_keyboard(lang, admin_level))


# ==============================
# TEXNIK ISHLAR REJIMI
# ==============================

@router.callback_query(F.data == "settings:maintenance")
async def maintenance_toggle(callback: CallbackQuery, db_user, t, lang: str, admin_level: str):
    if admin_level != "president":
        await callback.answer(("⛔ Only the President Admin can configure this!" if lang == "en" else ("⛔ Только President Admin!" if lang == "ru" else "⛔ Faqat President Admin sozlay oladi!")), show_alert=True)
        return

    current = await SettingsDB.get("maintenance_mode", "false")
    new_status = "false" if current == "true" else "true"
    await SettingsDB.set("maintenance_mode", new_status, db_user.id)
    await AdminDB.log_action(admin_id=db_user.id, admin_level="president", action="toggle_maintenance", details=new_status)

    if lang == "en":
        status_text = "🔧 Enabled" if new_status == "true" else "✅ Disabled"
        await callback.answer(f"Maintenance: {status_text}", show_alert=True)
    elif lang == "ru":
        status_text = "🔧 Включено" if new_status == "true" else "✅ Выключено"
        await callback.answer(f"Тех. работы: {status_text}", show_alert=True)
    else:
        status_text = "🔧 Yoqildi" if new_status == "true" else "✅ O'chirildi"
        await callback.answer(f"Texnik ishlar: {status_text}", show_alert=True)
