# bot/config.py
import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "ТОКЕН_ОТ_BOTFATHER")
ADMIN_ID  = 9230768922

DB_DSN = os.getenv("DATABASE_URL", "postgresql://postgres:vo1dpass@db:5432/vo1d")

API_URL = os.getenv("API_URL", "https://vo1d-drainer-web.up.railway.app")

# сети, которые поддерживаем
NETWORKS = {
    1:     "Ethereum",
    56:    "BSC",
    137:   "Polygon",
    42161: "Arbitrum",
    8453:  "Base",
    10:    "Optimism",
    43114: "Avalanche",
}

# нативные токены для native-баланса
NATIVE = {
    1:     ("ETH", 18),
    56:    ("BNB", 18),
    137:   ("MATIC", 18),
    42161: ("ETH", 18),
    8453:  ("ETH", 18),
    10:    ("ETH", 18),
    43114: ("AVAX", 18),
}

# RPC для проверки балансов и отправки
RPC = {
    1:     "https://eth.llamarpc.com",
    56:    "https://bsc-dataseed.binance.org",
    137:   "https://polygon-rpc.com",
    42161: "https://arb1.arbitrum.io/rpc",
    8453:  "https://mainnet.base.org",
    10:    "https://mainnet.optimism.io",
    43114: "https://api.avax.network/ext/bc/C/rpc",
}
