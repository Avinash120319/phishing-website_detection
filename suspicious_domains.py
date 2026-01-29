SUSPICIOUS_DOMAINS = {
    # --- Piracy / Streaming ---
    "movierulz", "movierulzfree", "movierulzpe",
    "bappam", "bappammovies",
    "ibomma", "ibommaone",
    "tamilyogi", "tamilrockers",
    "filmyzilla", "bolly4u",
    "123movies", "fmovies", "moviesda",
    "extramovies", "katmoviehd",

    # --- Cracked / Warez ---
    "cracked", "keygen", "serialkey",
    "piratebay", "thepiratebay",
    "1337x", "rarbg", "yts",

    # --- Fake wallets / scams ---
    "paytm-offer", "paytm-reward",
    "phonepe-cash", "googlepay-reward",
    "upi-bonus", "upi-reward",
    "freebitcoin", "earnbitcoin",

    # --- Adult / risky ---
    "pornhub", "xvideos", "xnxx",
    "redtube", "youjizz",

    # --- URL shorteners (risky) ---
    "bit.ly", "tinyurl", "shorturl",
    "rb.gy", "t.co", "is.gd",

    # --- Scam keywords ---
    "free-gift", "claim-now", "verify-account",
    "login-secure", "account-alert",
    "update-kyc", "urgent-action"
}
def is_suspicious(domain: str) -> bool:
    return any(s in domain for s in SUSPICIOUS_DOMAINS)
