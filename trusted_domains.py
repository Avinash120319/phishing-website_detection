TRUSTED_DOMAINS = {
    # ================== BANKING & PAYMENTS (INDIA) ==================
    "upi.org.in",
    "paytm.com", "phonepe.com", "googlepay.com",
    "bharatpe.com", "razorpay.com", "cashfree.com",

    "sbi.co.in", "onlinesbi.sbi",
    "hdfcbank.com", "icicibank.com", "axisbank.com",
    "kotak.com", "indusind.com", "yesbank.in",
    "bankofbaroda.in", "canarabank.com", "pnbindia.in",
    "unionbankofindia.co.in", "idfcfirstbank.com",
    "federalbank.co.in", "rblbank.com", "bandhanbank.com",

    # ================== GOVERNMENT (INDIA) ==================
    "gov.in", "nic.in",
    "uidai.gov.in", "incometax.gov.in",
    "digilocker.gov.in", "cowin.gov.in",
    "parivahan.gov.in", "passportindia.gov.in",

    # ================== GLOBAL TECH ==================
    "google.com", "youtube.com", "gmail.com",
    "cloud.google.com",
    "microsoft.com", "live.com", "outlook.com",
    "office.com", "azure.microsoft.com",
    "apple.com", "icloud.com",
    "openai.com", "chat.openai.com","chatgpt.com",

    # ================== DEV & CLOUD ==================
    "github.com", "gitlab.com", "bitbucket.org",
    "aws.amazon.com", "cloudflare.com",
    "digitalocean.com", "vercel.com",
    "netlify.app",

    # ================== SOCIAL MEDIA ==================
    "facebook.com", "instagram.com",
    "whatsapp.com", "web.whatsapp.com",
    "twitter.com", "x.com",
    "linkedin.com", "snapchat.com",
    "reddit.com", "discord.com",

    # ================== E-COMMERCE ==================
    "amazon.in", "amazon.com",
    "flipkart.com", "myntra.com",
    "ajio.com", "snapdeal.com",
    "meesho.com", "ebay.com",
    "shopify.com",

    # ================== STREAMING ==================
    "netflix.com", "primevideo.com",
    "hotstar.com", "spotify.com",
    "wynk.in", "jiosaavn.com",

    # ================== EDUCATION ==================
    "coursera.org", "edx.org",
    "udemy.com", "nta.ac.in",
    "ugc.ac.in",

    # ================== TELECOM ==================
    "airtel.in", "jio.com",
    "vi.in", "bsnl.co.in",

    # ================== TRAVEL ==================
    "irctc.co.in", "makemytrip.com",
    "goibibo.com", "booking.com",
    "airbnb.com",

    # ================== GENERAL TRUST ==================
    "wikipedia.org", "stackoverflow.com",
    "quora.com", "medium.com"
}
def is_trusted(domain: str) -> bool:
    domain = domain.lower().strip()

    return any(
        domain == d or domain.endswith("." + d)
        for d in TRUSTED_DOMAINS
    )