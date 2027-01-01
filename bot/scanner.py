# bot/scanner.py — VO1D v10 multichain reader
# EVM + Tron + TON + Solana, fallback RPC, API-key headers, retries
import asyncio
import aiohttp
from web3 import Web3
from config import (
    RPC, TOKENS, NATIVE,
    TRON_USDT, TRON_RPC, TRON_API_KEY,
    TON_USDT_JETTON, TON_API_KEY,
    SOL_USDT, SOL_RPC
)

ERC20_ABI = [{
    "constant": True,
    "inputs": [{"name": "_owner", "type": "address"}],
    "name": "balanceOf",
    "outputs": [{"name": "", "type": "uint256"}],
    "type": "function"
}]

PRICES = {
    "USDT": 1, "USDC": 1, "DAI": 1, "BUSD": 1,
    "WETH": 3420, "ETH": 3420, "WBTC": 97000,
    "BNB": 610, "WBNB": 610, "MATIC": 0.22,
    "WAVAX": 22.5, "AVAX": 22.5,
    "LINK": 14.6, "UNI": 7.9, "AAVE": 245,
    "LDO": 0.95, "PEPE": 0.0000105, "SHIB": 0.0000122,
    "stETH": 3415, "wstETH": 3970, "rETH": 3780,
    "CAKE": 2.4, "BTCB": 97000,
    "ARB": 0.42, "OP": 0.88, "JOE": 0.4,
    "TON": 6.5, "GRAM": 6.5, "SOL": 172,
    "USDe": 1, "sUSDe": 1.17, "USDS": 1,
    "FRAX": 1, "LUSD": 1, "GHO": 1,
    "crvUSD": 1, "PYUSD": 1, "FDUSD": 1,
    "cbETH": 3640, "SNX": 1.45, "CRV": 0.48, "COMP": 32,
    "MKR": 1510
}


def price_of(sym: str) -> float:
    return PRICES.get(sym, 0)


# ---------- EVM ----------
def _w3(chain_id: int):
    """Пробуем все RPC из списка, пока не найдём живой."""
    for rpc in RPC.get(chain_id, []):
        try:
            w3 = Web3(Web3.HTTPProvider(rpc, request_kwargs={"timeout": 6}))
            if w3.is_connected():
                return w3
        except Exception:
            continue
    return None


async def read_evm(chain_id: int, address: str):
    w3 = _w3(chain_id)
    if not w3:
        return []
    out = []
    try:
        cs = Web3.to_checksum_address(address)
    except Exception:
        return []

    # native
    nat_sym, nat_dec = NATIVE.get(chain_id, ("ETH", 18))
    try:
        bal = w3.eth.get_balance(cs)
        if bal > 0:
            human = bal / (10 ** nat_dec)
            out.append({
                "token": "native",
                "symbol": nat_sym,
                "amount": human,
                "usd": human * price_of(nat_sym),
                "network": str(chain_id)
            })
    except Exception:
        pass

    # tokens
    for sym, addr, dec in TOKENS.get(chain_id, []):
        try:
            contract = w3.eth.contract(
                address=Web3.to_checksum_address(addr),
                abi=ERC20_ABI
            )
            bal = contract.functions.balanceOf(cs).call()
            if bal > 0:
                human = bal / (10 ** dec)
                out.append({
                    "token": addr,
                    "symbol": sym,
                    "amount": human,
                    "usd": human * price_of(sym),
                    "network": str(chain_id)
                })
        except Exception:
            continue
    return out


# ---------- TRON (USDT TRC20) ----------
async def _http_get_json(url: str, headers: dict = None, retries: int = 2):
    headers = headers or {}
    for attempt in range(retries + 1):
        try:
            async with aiohttp.ClientSession() as s:
                async with s.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=8)) as r:
                    if r.status == 429:
                        await asyncio.sleep(1.5 * (attempt + 1))
                        continue
                    if r.status != 200:
                        continue
                    return await r.json()
        except Exception:
            await asyncio.sleep(0.5 * (attempt + 1))
    return None


async def read_tron(address: str):
    out = []
    headers = {}
    if TRON_API_KEY:
        headers["TRON-PRO-API-KEY"] = TRON_API_KEY
    j = await _http_get_json(f"{TRON_RPC}/v1/accounts/{address}", headers=headers)
    if not j:
        return []
    try:
        for d in j.get("data", []):
            for trc in d.get("trc20", []):
                for contract, bal in trc.items():
                    if contract == TRON_USDT:
                        human = int(bal) / 1_000_000
                        if human > 0:
                            out.append({
                                "token": TRON_USDT,
                                "symbol": "USDT",
                                "amount": human,
                                "usd": human,
                                "network": "tron"
                            })
    except Exception:
        pass
    return out


# ---------- TON (USDT Jetton) ----------
async def read_ton(address: str):
    out = []
    url = f"https://tonapi.io/v2/accounts/{address}/jettons"
    headers = {}
    if TON_API_KEY:
        headers["Authorization"] = f"Bearer {TON_API_KEY}"
    j = await _http_get_json(url, headers=headers)
    if not j:
        return []
    try:
        for jw in j.get("balances", []):
            jet = jw.get("jetton", {}) or {}
            if jet.get("address") == TON_USDT_JETTON:
                dec = jet.get("decimals", 6)
                raw = int(jw.get("balance", 0))
                human = raw / (10 ** dec)
                if human > 0:
                    out.append({
                        "token": TON_USDT_JETTON,
                        "symbol": "USDT",
                        "amount": human,
                        "usd": human,
                        "network": "ton"
                    })
    except Exception:
        pass
    return out


# ---------- SOLANA (USDT SPL) ----------
async def read_solana(address: str):
    out = []
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "getTokenAccountsByOwner",
        "params": [
            address,
            {"mint": SOL_USDT},
            {"encoding": "jsonParsed"}
        ]
    }
    try:
        async with aiohttp.ClientSession() as s:
            async with s.post(
                SOL_RPC, json=payload,
                timeout=aiohttp.ClientTimeout(total=8)
            ) as r:
                if r.status != 200:
                    return []
                j = await r.json()
        for a in j.get("result", {}).get("value", []):
            info = a.get("account", {}).get("data", {}).get("parsed", {}).get("info", {})
            amount = info.get("tokenAmount", {}).get("uiAmount") or 0
            if amount > 0:
                out.append({
                    "token": SOL_USDT,
                    "symbol": "USDT",
                    "amount": amount,
                    "usd": amount,
                    "network": "solana"
                })
    except Exception:
        pass
    return out


# ---------- общий вход ----------
async def read_all_balances(chain, address: str):
    """
    chain: int (EVM chain_id) | 'tron' | 'ton' | 'solana'
    Возвращает список dict: {token, symbol, amount, usd, network}
    """
    c = str(chain)
    try:
        if c == "tron":
            return await read_tron(address)
        if c == "ton":
            return await read_ton(address)
        if c == "solana":
            return await read_solana(address)
        return await read_evm(int(c), address)
    except Exception:
        return []
