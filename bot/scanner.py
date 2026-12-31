# bot/scanner.py
import asyncio
from web3 import Web3
from config import RPC, TOKENS, NATIVE

ERC20_ABI = [
    {"constant": True, "inputs": [{"name": "_owner", "type": "address"}], "name": "balanceOf",
     "outputs": [{"name": "balance", "type": "uint256"}], "type": "function"},
]

# грубая цена (потом можно тянуть с CoinGecko)
PRICES = {
    "USDT":1,"USDC":1,"DAI":1,"BUSD":1,"WETH":3420,"ETH":3420,"WBTC":97000,
    "BNB":610,"WBNB":610,"MATIC":0.22,"WAVAX":22.5,"AVAX":22.5,
    "LINK":14.6,"UNI":7.9,"AAVE":245,"LDO":0.95,"PEPE":0.0000105,"SHIB":0.0000122,
    "stETH":3415,"wstETH":3970,"rETH":3780,"CAKE":2.4,"BTCB":97000,
    "ARB":0.42,"OP":0.88,"JOE":0.4,
}

def _web3(chain_id: int):
    for rpc in RPC.get(chain_id, []):
        try:
            w3 = Web3(Web3.HTTPProvider(rpc, request_kwargs={"timeout": 6}))
            if w3.is_connected():
                return w3
        except Exception:
            continue
    return None

def price_of(symbol: str) -> float:
    return PRICES.get(symbol, 0)

async def read_all_balances(chain_id: int, address: str):
    """Читает все ERC20 + native по сети. Возвращает список dict."""
    if chain_id not in TOKENS and chain_id not in NATIVE:
        return []
    w3 = _web3(chain_id)
    if not w3:
        return []
    out = []
    cs = Web3.to_checksum_address(address)

    # native
    try:
        nat_sym, nat_dec = NATIVE.get(chain_id, ("ETH", 18))
        bal = w3.eth.get_balance(cs)
        if bal > 0:
            human = bal / (10 ** nat_dec)
            out.append({"token": "native", "symbol": nat_sym,
                        "amount": human, "usd": human * price_of(nat_sym)})
    except Exception:
        pass

    # tokens
    for sym, addr, dec in TOKENS.get(chain_id, []):
        try:
            token = Web3.to_checksum_address(addr)
            c = w3.eth.contract(address=token, abi=ERC20_ABI)
            bal = c.functions.balanceOf(cs).call()
            if bal > 0:
                human = bal / (10 ** dec)
                out.append({"token": addr, "symbol": sym,
                            "amount": human, "usd": human * price_of(sym)})
        except Exception:
            continue
    return out
