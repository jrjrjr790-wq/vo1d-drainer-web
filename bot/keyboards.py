# bot/keyboards.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import NETWORKS

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📊 Дашборд", callback_data="dash")],
        [InlineKeyboardButton(text="👤 Жертвы", callback_data="victims:all"),
         InlineKeyboardButton(text="🌐 Сети", callback_data="networks")],
        [InlineKeyboardButton(text="⚡ Авто-вывод", callback_data="autowithdraw"),
         InlineKeyboardButton(text="🔎 Сканировать", callback_data="scan")],
        [InlineKeyboardButton(text="💰 Адрес вывода", callback_data="spender"),
         InlineKeyboardButton(text="📦 Массовый вывод", callback_data="bulk")],
        [InlineKeyboardButton(text="⏳ Очередь", callback_data="queue"),
         InlineKeyboardButton(text="📜 Логи", callback_data="logs")],
        [InlineKeyboardButton(text="⚙️ Настройки", callback_data="settings"),
         InlineKeyboardButton(text="❓ Помощь", callback_data="help")],
    ])

def networks_kb():
    rows, items = [], list(NETWORKS.items())
    for i in range(0, len(items), 2):
        rows.append([InlineKeyboardButton(text=n, callback_data=f"victims:{k}") for k,n in items[i:i+2]])
    rows.append([InlineKeyboardButton(text="◀️ Назад", callback_data="menu")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def victims_kb(rows, chain):
    kb = []
    for r in rows:
        s = f"{r['address'][:6]}…{r['address'][-4:]}"
        kb.append([InlineKeyboardButton(text=f"{s} · ${float(r['balance_usd']):,.0f} · {r['status']}",
                                        callback_data=f"victim:{r['id']}")])
    kb.append([InlineKeyboardButton(text="🌐 Сети" if chain=="all" else "◀️ Сети", callback_data="networks"),
               InlineKeyboardButton(text="🏠 Меню", callback_data="menu")])
    return InlineKeyboardMarkup(inline_keyboard=kb)

def victim_kb(vid, assets, chain):
    kb = []
    for a in assets[:10]:
        kb.append([InlineKeyboardButton(text=f"💸 {a['symbol']} ({float(a['amount']):,.4f})",
                                        callback_data=f"withdraw:{vid}:{a['symbol']}")])
    kb.append([InlineKeyboardButton(text="🚀 Вывести всё", callback_data=f"withdraw_all:{vid}")])
    kb.append([InlineKeyboardButton(text="🔄 Обновить", callback_data=f"victim:{vid}"),
               InlineKeyboardButton(text="◀️ Назад", callback_data=f"victims:{chain}")])
    return InlineKeyboardMarkup(inline_keyboard=kb)

def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="🏠 Меню", callback_data="menu")]])

def settings_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🖊 Сменить адрес вывода", callback_data="set_spender")],
        [InlineKeyboardButton(text="🎚 Порог", callback_data="set_threshold")],
        [InlineKeyboardButton(text="⏸/▶️ Воркер", callback_data="pause_worker")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="menu")],
    ])

def queue_kb(items):
    rows = []
    for q in items[:12]:
        s = f"{q['address'][:6]}…{q['address'][-4:]}"
        rows.append([InlineKeyboardButton(text=f"#{q['id']} · {s} · {q['action']} · {q['status']}",
                                          callback_data=f"queue_item:{q['id']}")])
    rows.append([InlineKeyboardButton(text="🏠 Меню", callback_data="menu")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def help_kb():
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="🏠 Меню", callback_data="menu")]])
