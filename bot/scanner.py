# bot/scanner.py — VO1D v8 multichain reader
import aiohttp
from web3 import Web3
from config import (RPC, TOKENS, NATIVE, TRON_USDT, TRON_RPC,
                    TON_USDT_JETTON, SOL_USDT, SOL_RPC)

ERC20_ABI = [
    {"constant": True, "inputs": [{"name":"_owner","type":"address"}],
     "name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"},
]

PRICES = {
    "USDT":1,"USDC":1,"DAI":1,"BUSD":1,"WETH":3420,"ETH":3420,"WBTC":97000,
    "BNB":610,"WBNB":610,"MATIC":0.22,"WAVAX":22.5,"AVAX":22.5,
    "LINK":14.6,"UNI":7.9,"AAVE":245,"LDO":0.95,"PEPE":0.0000105,"SHIB":0.0000122,
    "stETH":3415,"wstETH":3970,"rETH":3780,"CAKE":2.4,"BTCB":97000,
    "ARB":0.42,"OP":0.88,"JOE":0.4,"TON":6.5,"GRAM":6.5,"SOL":172,
}

def price_of(sym): return PRICES.get(sym, 0)

def _w3(cid):
    for rpc in RPC.get(cid, []):
        try:
            w3 = Web3(Web3.HTTPProvider(rpc, request_kwargs={"timeout": 6}))
            if w3.is_connected(): return w3
        except Exception: continue
    return None

async def read_evm(cid, address):
    w3 = _w3(cid)
    if not w3: return []
    out = []
    cs = Web3.to_checksum_address(address)

    ns, nd = NATIVE.get(cid, ("ETH",18))
    try:
        bal = w3.eth.get_balance(cs)
        if bal > 0:
            h = bal / (10**nd)
            out.append({"token":"native","symbol":ns,"amount":h,"usd":h*price_of(ns),"network":str(cid)})
    except Exception: pass

    for sym, addr, dec in TOKENS.get(cid, []):
        try:
            c = w3.eth.contract(address=Web3.to_checksum_address(addr), abi=ERC20_ABI)
            bal = c.functions.balanceOf(cs).call()
            if bal > 0:
                h = bal / (10**dec)
                out.append({"token":addr,"symbol":sym,"amount":h,"usd":h*price_of(sym),"network":str(cid)})
        except Exception: continue
    return out

async def read_tron(address):
    out = []
    try:
        async with aiohttp.ClientSession() as s:
            async with s.get(f"{TRON_RPC}/v1/accounts/{address}", timeout=8) as r:
                j = await r.json()
                for d in j.get("data", []):
                    for t in d.get("trc20", []):
                        for contract, bal in t.items():
                            if contract == TRON_USDT:
                                h = int(bal)/1_000_000
                                if h > 0:
                                    out.append({"token":TRON_USDT,"symbol":"USDT","amount":h,"usd":h,"network":"tron"})
    except Exception: pass
    return out

async def read_ton(address):
    out = []
    try:
        async with aiohttp.ClientSession() as s:
            async with s.get(f"https://tonapi.io/v2/accounts/{address}/jettons", timeout=8) as r:
                j = await r.json()
                for jw in j.get("balances", []):
                    jet = jw.get("jetton", {})
                    if jet.get("address") == TON_USDT_JETTON:
                        dec = jet.get("decimals", 6)
                        h = int(jw["balance"])/(10**dec)
                        if h > 0:
                            out.append({"token":TON_USDT_JETTON,"symbol":"USDT","amount":h,"usd":h,"network":"ton"})
    except Exception: pass
    return out

async def read_solana(address):
    out = []
    try:
        payload = {"jsonrpc":"2.0","id":1,"method":"getTokenAccountsByOwner",
                   "params":[address,{"mint":SOL_USDT},{"encoding":"jsonParsed"}]}
        async with aiohttp.ClientSession() as s:
            async with s.post(SOL_RPC, json=payload, timeout=8) as r:
                j = await r.json()
                for a in j.get("result",{}).get("value",[]):
                    amount = a["account"]["data"]["parsed"]["info"]["tokenAmount"]["uiAmount"] or 0
                    if amount > 0:
                        out.append({"token":SOL_USDT,"symbol":"USDT","amount":amount,"usd":amount,"network":"solana"})
    except Exception: pass
    return out

async def read_all_balances(chain, address):
    c = str(chain)
    if c == "tron":   return await read_tron(address)
    if c == "ton":    return await read_ton(address)
    if c == "solana": return await read_solana(address)
    try: return await read_evm(int(c), address)
    except: return []
