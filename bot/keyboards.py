# bot/keyboards.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import NETWORKS

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📊 Дашборд", callback_data="dash")],
        [
            InlineKeyboardButton(text="👤 Жертвы", callback_data="victims:all"),
            InlineKeyboardButton(text="🌐 Сети", callback_data="networks"),
        ],
        [
            InlineKeyboardButton(text="💰 Адрес вывода", callback_data="spender"),
            InlineKeyboardButton(text="⚙️ Настройки", callback_data="settings"),
        ],
        [InlineKeyboardButton(text="⏳ Очередь", callback_data="queue")],
        [InlineKeyboardButton(text="❓ Помощь", callback_data="help")],
    ])

def networks_kb():
    rows = []
    items = list(NETWORKS.items())
    for i in range(0, len(items), 2):
        row = []
        for cid, name in items[i:i+2]:
            row.append(InlineKeyboardButton(text=name, callback_data=f"victims:{cid}"))
        rows.append(row)
    rows.append([InlineKeyboardButton(text="◀️ Назад", callback_data="menu")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def victims_kb(rows, chain_id: int | str):
    kb_rows = []
    for r in rows:
        short = f"{r['address'][:6]}…{r['address'][-4:]}"
        kb_rows.append([
            InlineKeyboardButton(
                text=f"{short} · ${float(r['balance_usd']):,.0f} · {r['status']}",
                callback_data=f"victim:{r['id']}"
            )
        ])
    nav = []
    if chain_id == "all":
        nav.append(InlineKeyboardButton(text="🌐 Сети", callback_data="networks"))
    else:
        nav.append(InlineKeyboardButton(text="◀️ Сети", callback_data="networks"))
    nav.append(InlineKeyboardButton(text="🏠 Меню", callback_data="menu"))
    kb_rows.append(nav)
    return InlineKeyboardMarkup(inline_keyboard=kb_rows)

def victim_kb(vid: int, assets, chain_id: int):
    kb_rows = []
    # кнопка «Вывести всё» — запускает FSM ввода адреса
    kb_rows.append([
        InlineKeyboardButton(text="💸 Вывести всё", callback_data=f"withdraw_all:{vid}:{chain_id}")
    ])
    # по каждому токену — отдельная кнопка
    for a in assets[:8]:
        kb_rows.append([
            InlineKeyboardButton(
                text=f"💸 {a['symbol']} ({float(a['amount']):,.4f})",
                callback_data=f"withdraw_token:{vid}:{a['id']}"
            )
        ])
    kb_rows.append([
        InlineKeyboardButton(text="🔄 Обновить", callback_data=f"victim:{vid}"),
        InlineKeyboardButton(text="◀️ Назад", callback_data=f"victims:{chain_id}"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=kb_rows)

def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🏠 Меню", callback_data="menu")]
    ])

def confirm_kb(action_id: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Подтвердить", callback_data=f"confirm:{action_id}"),
            InlineKeyboardButton(text="❌ Отмена", callback_data="menu"),
        ]
    ])

def settings_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🖊 Сменить адрес вывода", callback_data="set_spender")],
        [InlineKeyboardButton(text="🎚 Порог баланса", callback_data="set_threshold")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="menu")],
    ])

def queue_kb(items):
    rows = []
    for q in items[:10]:
        short = f"{q['address'][:6]}…{q['address'][-4:]}"
        rows.append([InlineKeyboardButton(
            text=f"#{q['id']} · {short} · {q['action']} · {q['status']}",
            callback_data=f"queue_item:{q['id']}"
        )])
    rows.append([InlineKeyboardButton(text="🏠 Меню", callback_data="menu")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def help_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🏠 Меню", callback_data="menu")]
    ])
