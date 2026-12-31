# bot/config.py
import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "TOKEN")
ADMIN_ID  = 9230768922
DB_DSN    = os.getenv("DATABASE_URL", "postgresql://postgres:pass@db:5432/vo1d")
API_URL   = os.getenv("API_URL", "https://vo1d-web.up.railway.app")

NETWORKS = {
    1:     "Ethereum",
    56:    "BSC",
    137:   "Polygon",
    42161: "Arbitrum",
    8453:  "Base",
    10:    "Optimism",
    43114: "Avalanche",
    59144: "Linea",
    324:   "zkSync",
    534352:"Scroll",
}

# RPC по сетям (fallback-список)
RPC = {
    1:     ["https://eth.llamarpc.com", "https://rpc.ankr.com/eth"],
    56:    ["https://bsc-dataseed.binance.org", "https://bsc-dataseed1.defibit.io"],
    137:   ["https://polygon-rpc.com", "https://polygon-bor-rpc.publicnode.com"],
    42161: ["https://arb1.arbitrum.io/rpc", "https://arbitrum-one.publicnode.com"],
    8453:  ["https://mainnet.base.org", "https://base.publicnode.com"],
    10:    ["https://mainnet.optimism.io", "https://optimism.publicnode.com"],
    43114: ["https://api.avax.network/ext/bc/C/rpc", "https://avalanche.publicnode.com"],
    59144: ["https://rpc.linea.build"],
    324:   ["https://mainnet.era.zksync.io"],
    534352:["https://rpc.scroll.io"],
}

NATIVE = {
    1:("ETH",18), 56:("BNB",18), 137:("MATIC",18),
    42161:("ETH",18), 8453:("ETH",18), 10:("ETH",18),
    43114:("AVAX",18), 59144:("ETH",18), 324:("ETH",18), 534352:("ETH",18),
}

# Все токены по сетям: (symbol, address, decimals)
TOKENS = {
    1: [
        ("USDT","0xdAC17F958D2ee523a2206206994597C13D831ec7",6),
        ("USDC","0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",6),
        ("DAI","0x6B175474E89094C44Da98b954EedeAC495271d0F",18),
        ("WETH","0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",18),
        ("WBTC","0x2260FAC5E5542a773Aa44fBCfeDf7C193bc2C599",8),
        ("LINK","0x514910771AF9Ca656af840dff83E8264EcF986CA",18),
        ("UNI","0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984",18),
        ("AAVE","0x7Fc66500c84A76Ad7e9c93437bFc5Ac33E2DDaE9",18),
        ("LDO","0x5A98FcBEA516Cf06857215779Fd812CA3beF1B32",18),
        ("PEPE","0x6982508145454Ce325dDbE47a25d4ec3d2311933",18),
        ("SHIB","0x95aD61b0a150d79219dCF64E1E6Cc01f0B64C4cE",18),
        ("stETH","0xae7ab96520DE3A18E5e111B5EaAb095312D7fE84",18),
        ("wstETH","0x7f39C581F595B53c5cb19bD0b3f8dA6c935E2Ca0",18),
        ("rETH","0xae78736Cd615f374D3085123A210448E74Fc6393",18),
    ],
    56: [
        ("USDT","0x55d398326f99059fF775485246999027B3197955",18),
        ("USDC","0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d",18),
        ("BUSD","0xe9e7CEA3DedcA5984780Bafc599bD69ADd087D56",18),
        ("WBNB","0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",18),
        ("CAKE","0x0E09FaBB73Bd3Ade0a17ECC321fD13a19e81cE82",18),
        ("BTCB","0x7130d2A12B9BCbFAe4f2634d864A1Ee1Ce3Ead9c",18),
    ],
    137: [
        ("USDT","0xc2132D05D31c914a87C6611C10748AEb04B58e8F",6),
        ("USDC","0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174",6),
        ("WETH","0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619",18),
        ("WBTC","0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6",8),
        ("LINK","0x53E0bca35eC356BD5ddDFebbD1Fc0fD03FaBad39",18),
    ],
    42161: [
        ("USDT","0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9",6),
        ("USDC","0xaf88d065e77c8cC2239327C5EDb3A432268e5831",6),
        ("ARB","0x912CE59144191C1204E64559FE8253a0e49E6548",18),
        ("WETH","0x82aF49447D8a07e3bd95BD0d56f35241523fBab1",18),
    ],
    8453: [
        ("USDC","0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",6),
        ("WETH","0x4200000000000000000000000000000000000006",18),
        ("DAI","0x50c5725949A6F0c72E6C4a641F24049A917DB0Cb",18),
    ],
    10: [
        ("USDT","0x94b008aA00579c1307B0EF2c499aD98a8ce58e58",6),
        ("USDC","0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85",6),
        ("OP","0x4200000000000000000000000000000000000042",18),
        ("WETH","0x4200000000000000000000000000000000000006",18),
    ],
    43114: [
        ("USDT","0x9702230A8Ea53601f5cD2dc00fDBc13d4dF4A8c7",6),
        ("USDC","0xB97EF9Ef8734C71904D8002F8b6Bc66Dd9c48a6E",6),
        ("WAVAX","0xB31f66AA3C1e785363F0875A1B74E27b85FD66c7",18),
        ("JOE","0x6e84a6216eA6dACC71eE8E6b0a5B7322EEbC0fDd",18),
    ],
    59144: [
        ("USDT","0xA219439258ca9da23C3527B27400D425A76f47E5",6),
        ("USDC","0x176211869cA2b568f2A7D4EE941E073a821EE1ff",6),
        ("WETH","0xe5D7C2a44FfDDf6b295A15c148167daaF76CF5D",18),
    ],
}
