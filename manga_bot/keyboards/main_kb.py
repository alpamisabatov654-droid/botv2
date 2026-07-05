"""
main_kb.py — Asosiy menyu tugmalari
"""

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def _get_t(lang: str):
    from locales import uz, ru, en
    if lang == "ru":
        return ru
    elif lang == "en":
        return en
    return uz


def get_main_keyboard(lang: str = "uz") -> ReplyKeyboardMarkup:
    t = _get_t(lang)
    builder = ReplyKeyboardBuilder()
    builder.row(KeyboardButton(text=t.BTN_MANGA), KeyboardButton(text=t.BTN_ANIME))
    builder.row(KeyboardButton(text=t.BTN_TOP), KeyboardButton(text=t.BTN_ONGOING))
    builder.row(KeyboardButton(text=t.BTN_SEARCH), KeyboardButton(text=t.BTN_FAVORITES))
    builder.row(KeyboardButton(text=t.BTN_HISTORY), KeyboardButton(text=t.BTN_NOTIFICATIONS))
    builder.row(KeyboardButton(text=t.BTN_PROFILE), KeyboardButton(text=t.BTN_LANGUAGE))
    builder.row(KeyboardButton(text=t.BTN_PREMIUM))
    builder.row(KeyboardButton(text=t.BTN_FEEDBACK))
    return builder.as_markup(resize_keyboard=True)


def get_admin_main_keyboard(lang: str = "uz", admin_level: str = None) -> ReplyKeyboardMarkup:
    t = _get_t(lang)
    builder = ReplyKeyboardBuilder()
    builder.row(KeyboardButton(text=t.BTN_MANGA), KeyboardButton(text=t.BTN_ANIME))
    builder.row(KeyboardButton(text=t.BTN_TOP), KeyboardButton(text=t.BTN_ONGOING))
    builder.row(KeyboardButton(text=t.BTN_SEARCH), KeyboardButton(text=t.BTN_FAVORITES))
    builder.row(KeyboardButton(text=t.BTN_HISTORY), KeyboardButton(text=t.BTN_NOTIFICATIONS))
    builder.row(KeyboardButton(text=t.BTN_PROFILE), KeyboardButton(text=t.BTN_LANGUAGE))
    # Premium tugmasi faqat President va Bosh Adminga ko'rinadi, Ishchi adminga ko'rinmaydi
    if admin_level in ("president", "head"):
        builder.row(KeyboardButton(text=t.BTN_PREMIUM))
    builder.row(KeyboardButton(text=t.BTN_FEEDBACK))
    builder.row(KeyboardButton(text="👑 Admin Panel"))
    return builder.as_markup(resize_keyboard=True)


def get_cancel_keyboard(lang: str = "uz") -> ReplyKeyboardMarkup:
    t = _get_t(lang)
    builder = ReplyKeyboardBuilder()
    builder.row(KeyboardButton(text=t.BTN_CANCEL))
    return builder.as_markup(resize_keyboard=True)


def get_skip_cancel_keyboard(lang: str = "uz") -> ReplyKeyboardMarkup:
    t = _get_t(lang)
    builder = ReplyKeyboardBuilder()
    builder.row(KeyboardButton(text=t.BTN_SKIP), KeyboardButton(text=t.BTN_CANCEL))
    return builder.as_markup(resize_keyboard=True)


def get_yes_no_keyboard(lang: str = "uz") -> ReplyKeyboardMarkup:
    t = _get_t(lang)
    builder = ReplyKeyboardBuilder()
    builder.row(KeyboardButton(text=t.BTN_YES), KeyboardButton(text=t.BTN_NO))
    return builder.as_markup(resize_keyboard=True)


def get_language_keyboard() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text="🇺🇿 O'zbek"),
        KeyboardButton(text="🇷🇺 Русский"),
    )
    builder.row(KeyboardButton(text="🇬🇧 English"))
    return builder.as_markup(resize_keyboard=True)
